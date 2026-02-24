import pandas as pd
import numpy as np
from tqdm import tqdm
import re

def isfloat(item):
    """Return True when ``item`` can be interpreted as a numeric value."""
    # A float / int is already numeric.
    if isinstance(item, (float, int, np.number)):
        return True

    # Strings that contain surrounding whitespace should be rejected.
    if isinstance(item, str):
        if len(item) != len(item.strip()):
            return False

        # Allow signed ints/floats with optional decimal part.
        numeric_pattern = re.compile(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)$")
        return bool(numeric_pattern.match(item))

    return False





def unique_pd(series, condition=None, sort_values = True, sort_index=False):
    ''' make Series of unique values and count amaunt of uniqe '''
    if condition is None:
        condition = series
    unq = series.groupby(condition).count()
    if sort_values is True:
        unq = unq.sort_values()
    if sort_index is True:
        unq = unq.sort_index()
    return unq





def find_and_replace_not_num_values(series, replace_to=0, inplace=False, astype=0, lops=False, list_values=False):
    '''find and replace values in series that are not numeric'''
    print(series.name)
    non_numeric_mask = ~series.fillna('ND').astype(str).str.isnumeric()
    candidate_values = unique_pd(series[non_numeric_mask]).index.to_list()
    list_str_unique_values = [value for value in candidate_values if not isfloat(value)]
    count = 1 if candidate_values else 0

    result_series = series if inplace else series.copy()
    result_series.replace(list_str_unique_values, replace_to, inplace=True)
    if astype is True:
        result_series = result_series.astype('float64')
    if lops is True:
        print(f'lops is: {count}')
    if list_values is True:
        print(f'list string unique values is: {list_str_unique_values}')
    return result_series, list_str_unique_values



def predict_null(series, predict_func, data):
    for i in range(0, len(series)):
        if list(series[i:i + 1].isna())[0] is True:
            series[i] = predict_func.predict(data[i:i + 1])



# def df_split_column_by_column(df,split_column, by_column):
#     df_split_column_by_column = pd.DataFrame()
#     for i in tqdm(list(set(df[by_column]))):
#         _ = df.loc[:, [by_column, split_column]][df[by_column] == i].groupby(split_column).count().sort_index()
#         df_split_column_by_column = pd.concat([df_split_column_by_column, _], axis=1)
#         df_split_column_by_column.rename(columns={by_column: i}, inplace=True)
#     column_count = df.loc[:, [split_column, by_column]].groupby([split_column]).count()
#     column_count.rename(columns={by_column: 'count'}, inplace=True)
#     fluoride_groupby_state = df.loc[:, [split_column, 'FLUORIDE']].groupby([split_column]).mean()
#     df_split_column_by_column_count = pd.concat([fluoride_groupby_state, column_count, df_split_column_by_column], axis=1)
#     return df_split_column_by_column_count

def df_split_column_by_column(df,split_column, by_column):
    df_split_column_by_column = df.groupby([split_column, by_column]).size().unstack()
    df_split_column_by_column_count = df.groupby([split_column]).agg({'FLUORIDE': 'mean', by_column: 'count'})
    df_split_column_by_column_count.rename(columns={by_column: 'count'}, inplace=True)
    return df_split_column_by_column_count
