# Killiverse

**source python env first**

source ~/Desktop/Killiverse/env/bin/activate

gcloud builds submit --tag gcr.io/killiverse/killiverse_1  --project=killiverse

gcloud run deploy --image gcr.io/killiverse/killiverse_1 --platform managed  --project=killiverse --allow-unauthenticated

https://cloud.google.com/run/docs/quickstarts/build-and-deploy/deploy-python-service 

~/google-cloud-sdk/bin/gcloud init

~/google-cloud-sdk/bin/gcloud services enable run.googleapis.com cloudbuild.googleapis.com

~/google-cloud-sdk/bin/gcloud run deploy --source .