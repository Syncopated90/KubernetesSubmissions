How to run the project:
- Go into the todo_app directory and follow the readme there.

Setup monitoring: follow the readme in monitoring/.

Apply gateway.yaml in the root directory if gateways are used. You also need to setup the relevant databases, scripts for this are found in dbscript.txt in the todo and pingpong directories.
## k3d:

## Google Kubernetes Engine:
Build the cluster with 

gcloud container clusters create dwk-cluster --zone=europe-north2-a --cluster-version=1.36 --disk-size=32 --num-nodes=2 --machine-type=e2-small

If necessary, move to the cluster with

gcloud container clusters get-credentials dwk-cluster --zone=europe-north2-a

When not in use, delete the cluster with

gcloud container clusters delete dwk-cluster --zone=europe-north2-a

To scale down the cluster when not in use, use

gcloud container clusters resize dwk-cluster --node-pool default-pool --num-nodes 0 --zone europe-north2-a

Scale up the cluster to 5 nodes with:

gcloud container clusters resize dwk-cluster --node-pool default-pool --num-nodes 5 --zone europe-north2-a

Upgrade the nodes in the cluster to medium ones with:

gcloud container node-pools update default-pool \
    --cluster=dwk-cluster \
    --zone=europe-north2-a \
    --machine-type=e2-medium

Activate the gateway API with

gcloud container clusters update dwk-cluster --location=europe-north2-a --gateway-api=standard

Generate the secret storage-sa-key in the directory with gcloud_key.json with
kubectl create secret generic storage-sa-key --from-file=gcloud_key.json=gcloud_key.json

## Pros and cons of DBaaS and managing your own database
### DBaaS:
- Pros: Spend less time managing the DB. Granular and transparent price options. Handles updates and backups, security and high availability. Can be cheaper overall if staff costs are included.
- Cons: Higher cost per compute units and storage volume, complex pricing structure. At least 30 % more expensive according to Google Cloud Assist (Gemini LLM). Need to learn new ways of interacting with the database, making backups etc.
### DIY:
- Pros: Larger choice of database managment systems. Highly customizable.
- Cons: Need to handle setup and patching, security, networking and backups manually. Noone to call when everything breaks.



### Prometheus query for exercise 4.3
sum(kube_pod_info{created_by_kind="StatefulSet", namespace="monitoring"})


# Exercise submissions for Devops with Kubernetes on MOOC.fi, from Helsinki university
## Chapter 2
- [1.1] https://github.com/Syncopated90/KubernetesSubmissions/releases/tag/1_1
- [1.2] https://github.com/Syncopated90/KubernetesSubmissions/tree/1.2
- [1.3] https://github.com/Syncopated90/KubernetesSubmissions/tree/1.3
- [1.4] https://github.com/Syncopated90/KubernetesSubmissions/tree/1.4
- [1.5] https://github.com/Syncopated90/KubernetesSubmissions/tree/1.5
- [1.6] https://github.com/Syncopated90/KubernetesSubmissions/tree/1.6
- [1.7] https://github.com/Syncopated90/KubernetesSubmissions/tree/1.7
- [1.8] https://github.com/Syncopated90/KubernetesSubmissions/tree/1.8
- [1.9] https://github.com/Syncopated90/KubernetesSubmissions/tree/1.9
- [1.10] https://github.com/Syncopated90/KubernetesSubmissions/tree/1.10
- [1.11] https://github.com/Syncopated90/KubernetesSubmissions/tree/1.11
- [1.12] https://github.com/Syncopated90/KubernetesSubmissions/tree/1.12
- [1.13] https://github.com/Syncopated90/KubernetesSubmissions/tree/1.13
## Chapter 3
- [2.1] https://github.com/Syncopated90/KubernetesSubmissions/tree/2.1
- [2.2] https://github.com/Syncopated90/KubernetesSubmissions/tree/2.2
- [2.3] https://github.com/Syncopated90/KubernetesSubmissions/tree/2.3
- [2.4] https://github.com/Syncopated90/KubernetesSubmissions/tree/2.4
- [2.5] https://github.com/Syncopated90/KubernetesSubmissions/tree/2.5
- [2.6] https://github.com/Syncopated90/KubernetesSubmissions/tree/2.6
- [2.7] https://github.com/Syncopated90/KubernetesSubmissions/tree/2.7
- [2.8] https://github.com/Syncopated90/KubernetesSubmissions/tree/2.8
- [2.9] https://github.com/Syncopated90/KubernetesSubmissions/tree/2.9
- [2.10] https://github.com/Syncopated90/KubernetesSubmissions/tree/2.10
## Chapter 4
- [3.1] https://github.com/Syncopated90/KubernetesSubmissions/tree/3.1
- [3.2] https://github.com/Syncopated90/KubernetesSubmissions/tree/3.2
- [3.3] https://github.com/Syncopated90/KubernetesSubmissions/tree/3.3
- [3.4] https://github.com/Syncopated90/KubernetesSubmissions/tree/3.4
- [3.5] https://github.com/Syncopated90/KubernetesSubmissions/tree/3.5
- [3.6] https://github.com/Syncopated90/KubernetesSubmissions/tree/3.6
- [3.7] https://github.com/Syncopated90/KubernetesSubmissions/tree/3.7
- [3.8] https://github.com/Syncopated90/KubernetesSubmissions/tree/3.8
- [3.9] https://github.com/Syncopated90/KubernetesSubmissions/tree/3.9
- [3.10] https://github.com/Syncopated90/KubernetesSubmissions/tree/3.10
- [3.11] https://github.com/Syncopated90/KubernetesSubmissions/tree/3.11
- [3.12] https://github.com/Syncopated90/KubernetesSubmissions/tree/3.12
## Chapter 5
- [4.1] https://github.com/Syncopated90/KubernetesSubmissions/tree/4.1
- [4.2] https://github.com/Syncopated90/KubernetesSubmissions/tree/4.2
- [4.3] https://github.com/Syncopated90/KubernetesSubmissions/tree/4.3
- [4.4] https://github.com/Syncopated90/KubernetesSubmissions/tree/4.4
- [4.5] https://github.com/Syncopated90/KubernetesSubmissions/tree/4.5
- [4.6] https://github.com/Syncopated90/KubernetesSubmissions/tree/4.6