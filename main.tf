terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~^> 3.0.2"
    }
  }
}

provider "docker" {}

variable "dockerhub_username" {
  type = string
}

resource "docker_image" "credit_app" {
  name = "${var.dockerhub_username}/credit-calculator:latest"
}

resource "docker_container" "credit_container" {
  name  = "credit-calculator-tf"
  image = docker_image.credit_app.image_id
  ports {
    internal = 5000
    external = 5000
  }
}
