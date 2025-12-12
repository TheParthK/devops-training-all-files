# local kubernetes cluster 
terraform {
  required_providers {
    kubernetes ={
        source = "hashicorp/kubernetes"
        version = "~> 2.23.0"
    }
  }
}

provider "kubernetes" {

  config_context = "minikube"
}