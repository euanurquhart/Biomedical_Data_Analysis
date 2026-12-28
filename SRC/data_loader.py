from pathlib import Path
import pandas as pd

def load_metadata(data_path):

    # Extract the four sample characteristics fields
    characteristics1 = []

    with open(data_path, "r") as file:
        for line in file:
            if line.startswith("!Sample_characteristics_ch1"):
                characteristics1.append(line.strip().split("\t")[1:])

    # Remove quotation marks and field labels
    for item in characteristics1:
        item[:] = [
            value.replace('"', '')
                 .replace("gender: ", "")
                 .replace("subject: ", "")
                 .replace("time: ", "")
                 .replace("tissue: ", "")
            for value in item
        ]

    # Organise the sample characteristics into a dictionary
    metadata = {
        "gender": characteristics1[0],
        "subject_id": characteristics1[1],
        "timepoint": characteristics1[2],
        "tissue": characteristics1[3]
    }

    # Convert the dictionary into a DataFrame
    metadata_df = pd.DataFrame(metadata)

    # Extract sample accession identifiers
    sample_ids = []

    with open(data_path, "r") as file:
        for line in file:
            if line.startswith("!Sample_geo_accession"):
                sample_ids = line.strip().split("\t")[1:]
                break

    # Remove quotation marks from sample identifiers
    sample_ids = [sample_id.replace('"', '') for sample_id in sample_ids]

    # Add sample identifiers to the metadata DataFrame
    metadata_df["sample_id"] = sample_ids

    return metadata_df

def load_expression(data_path):

    # Find the start of the expression table
    with open(data_path, "r") as file:
        for i, line in enumerate(file):
            if line.startswith("!series_matrix_table_begin"):
                table_start = i
                break

    # Load the expression matrix
    expression_df = pd.read_csv(
        data_path,
        sep="\t",
        skiprows=table_start + 1
    )

    # Remove the GEO table-end marker
    expression_df = expression_df[
        expression_df["ID_REF"] != "!series_matrix_table_end"
    ]

    # Set feature identifiers as the DataFrame index
    expression_df = expression_df.set_index("ID_REF")

    return expression_df

def load_annotations(annotation_path):

    # Load the platform annotation data
    annotation_df = pd.read_csv(
        annotation_path,
        sep="\t",
        skiprows=3
    )

    return annotation_df