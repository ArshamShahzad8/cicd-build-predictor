// Jenkins declarative pipeline - CI/CD Build Failure Prediction
// Author: Aarsham Shahzad (FA23-BSE-130)
pipeline {
    agent any

    environment {
        DOCKER_IMAGE = 'aarsham/cicd-build-predictor'   // change to <your-dockerhub-username>/cicd-build-predictor
        IMAGE_TAG    = "v1.${BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t $DOCKER_IMAGE:$IMAGE_TAG -t $DOCKER_IMAGE:latest .'
                sh 'docker images $DOCKER_IMAGE'
            }
        }

        stage('Push Docker Image') {
            steps {
                // 'dockerhub-creds' = Username/Password credential in Jenkins Credentials Manager
                withCredentials([usernamePassword(credentialsId: 'dockerhub-creds',
                                                  usernameVariable: 'DH_USER',
                                                  passwordVariable: 'DH_TOKEN')]) {
                    sh 'echo "$DH_TOKEN" | docker login -u "$DH_USER" --password-stdin'
                    sh 'docker push $DOCKER_IMAGE:$IMAGE_TAG'
                    sh 'docker push $DOCKER_IMAGE:latest'
                }
            }
        }

        stage('Deploy Application') {
            steps {
                sh 'mkdir -p test/output'
                sh 'docker compose down --remove-orphans || true'
                sh 'docker compose up --abort-on-container-exit'
                sh 'echo "---- predictions.csv (first 10 rows) ----" && head -n 11 test/output/predictions.csv'
            }
        }
    }

    post {
        always {
            sh 'docker logout || true'
            archiveArtifacts artifacts: 'test/output/predictions.csv', allowEmptyArchive: true
        }
        success { echo "Pipeline finished: image $DOCKER_IMAGE:$IMAGE_TAG deployed." }
        failure { echo 'Pipeline failed - check the stage logs above.' }
    }
}
