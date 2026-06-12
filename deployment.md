# Killiverse

**source python env first**
```
source ~/Desktop/Killiverse/env/bin/activate
```
```
gcloud builds submit --tag gcr.io/killiverse/killiverse_1  --project=killiverse

gcloud run deploy --image gcr.io/killiverse/killiverse_1 --platform managed  --project=killiverse --allow-unauthenticated
```

https://cloud.google.com/run/docs/quickstarts/build-and-deploy/deploy-python-service 

DO FOLLOWING STEPS, all file paths should be relative in the app.
```
~/google-cloud-sdk/bin/gcloud init

~/google-cloud-sdk/bin/gcloud services enable run.googleapis.com cloudbuild.googleapis.com

~/google-cloud-sdk/bin/gcloud run deploy my-service \
  --source . \
  --region us-west1 \
  --cpu 8 \
  --memory 32Gi \
  --allow-unauthenticated
```

## how to give a service access to google cloud storage bucket

1. Deploy your service (Ex. my-service)
2. Find service account
```
   gcloud run services describe my-service \
      --region=us-west1 \
      --format="value(spec.template.spec.serviceAccountName)"
```
3. Grant read access to your bucket - PROJECT_ID here will be 'killiverse', service accounts from previous command
```
    gcloud projects add-iam-policy-binding PROJECT_ID \
      --member=serviceAccount:my-python-app@my-project.iam.gserviceaccount.com \
      --role=roles/storage.objectViewer
```
4. OR grant access to only specific bucket
```
    gcloud storage buckets add-iam-policy-binding my-bucket-name \
    --member=serviceAccount:my-python-app@my-project.iam.gserviceaccount.com \
    --role=roles/storage.objectViewer
```
5. Get access to bucket from code
```
from google.cloud import storage

def read_file(bucket_name, file_name):
    client = storage.Client()
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(file_name)
    return blob.download_as_text()

data = read_file("my-bucket-name", "data/myfile.csv")
print(data[:500])  # Show first 500 chars
```
## Running app.py on local machine while it can access data on google cloud storage bucket
```
gcloud auth application-default login 
```

## Credentials saved to 
```
/Users/abhinav_mittal/.config/gcloud/application_default_credentials.json
```

## Got a warning on setting server on Rue's machine

```
Your application has authenticated using end user credentials from Google Cloud SDK without a quota project. You might receive a "quota exceeded" or "API not enabled" error. See the following page for troubleshooting: https://cloud.google.com/docs/authentication/adc-troubleshooting/user-creds.
```