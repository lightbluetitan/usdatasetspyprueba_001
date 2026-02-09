import pandas as pd
import pytest

from usdatasets.core import list_datasets, load_dataset


def test_list_datasets_returns_list():
    datasets = list_datasets()
    assert isinstance(datasets, list)


def test_list_datasets_not_empty():
    datasets = list_datasets()
    assert len(datasets) > 0


def test_list_datasets_sorted():
    datasets = list_datasets()
    assert datasets == sorted(datasets)


def test_load_dataset_returns_dataframe():
    name = list_datasets()[0]
    df = load_dataset(name)
    assert isinstance(df, pd.DataFrame)


def test_load_dataset_invalid_name():
    with pytest.raises(ValueError):
        load_dataset("this_dataset_does_not_exist")
