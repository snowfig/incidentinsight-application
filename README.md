# IncidentInsight Application

This is the application for my Cloud for SSS project. It lets users upload incident reports with a description, view the reports, and download them again.

The application has two parts:
1. A website hosted on Azure App Service.
2. An API hosted on two Azure virtual machines. Reports are stored in Azure Blob Storage.

## Testing

From the application repository, install the dependencies and run the tests:

```
python -m pip install -r api/requirements.txt pytest httpx
python -m pytest -q
```

## Deployment

GitHub Actions runs the tests before deploying the website and updating the API on both VMs. The workflow needs the required Azure identity, permissions, variables, and secrets.

The infrastructure is managed separately in the [infrastructure repository](https://github.com/snowfig/incidentinsight-infrastructure).