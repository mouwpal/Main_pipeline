pipeline {
  agent any
  environment {
    IMAGE = "mouwpal/python-app:${BUILD_NUMBER}"
  }
  stages {
    stage('Build') {
      steps { sh 'docker build -t $IMAGE .' }
    }
    stage('Test') {
      steps { sh 'docker run --rm $IMAGE python -m pytest' }
    }
    stage('Push') {
      steps {
        withCredentials([usernamePassword(credentialsId: 'dockerhub', usernameVariable: 'U', passwordVariable: 'P')]) {
          sh 'echo "$P" | docker login -u "$U" --password-stdin'
          sh 'docker push $IMAGE'
        }
      }
    }
    stage('Deploy') {
      steps {
        sh 'docker rm -f myapp || true'
        sh 'docker run -d --name myapp -p 5000:8000 $IMAGE'
      }
    }
  }
}
