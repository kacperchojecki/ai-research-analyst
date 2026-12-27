import pandas as pd


def get_value(df, section, label, label_col, col, subsection=None):
    section_row = None
    for row in range(df.shape[0]):
        if str(df.iloc[row, label_col]).strip() == section:
            section_row = row
            break
    if section_row is None:
        raise ValueError(f"Section {section} not found")
    if subsection is not None:
        sub_row = None
        for row in range(section_row + 1, df.shape[0]):
            if str(df.iloc[row, label_col]).strip() == subsection:
                sub_row = row
                break
        if sub_row is None:
            raise ValueError(f"{subsection} not found under {section}")
        section_row = sub_row
    for row in range(section_row + 1, df.shape[0]):
        if str(df.iloc[row, label_col]).strip() == label:
            return df.iloc[row, col]
    raise ValueError(f"{label} not found under {section}")

def find_column(df, text):
    for row in range(df.shape[0]):
        for col in range(df.shape[1]):
            if text in str(df.iloc[row, col]):
                return col
    raise ValueError(f"{text} not found") 