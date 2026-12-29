import os
import mlflow
from mlflow.tracking import MlflowClient

def setup_mlflow():
    tracking_uri = os.getenv(
        "MLFLOW_TRACKING_URI",
        "sqlite:////content/drive/MyDrive/ticketrouter-mlflow/mlflow.db"
    )
    mlflow.set_tracking_uri(tracking_uri)

    client = MlflowClient()
    if client.get_experiment_by_name("ticket-router-v2") is None:
        client.create_experiment(
            "ticket-router-v2",
            artifact_location="/content/drive/MyDrive/ticketrouter-mlflow/artifacts"
        )

    mlflow.set_experiment("ticket-router-v2")
