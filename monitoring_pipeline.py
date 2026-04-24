import pandas as pd 
import numpy as np 
import mlflow.sklearn 
from evidently.report import Report 
from evidently.metric_preset import DataDriftPreset 
from evidently.test_suite import TestSuite 
from evidently.tests import TestShareOfDriftedColumns, TestMeanInNSigmas 
from datetime import datetime 
import os 

os.makedirs('reports', exist_ok=True) 