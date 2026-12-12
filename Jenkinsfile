
pipeline {
    agent any

    environment {
        IMAGE_NAME = 'python-devops'
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/FaizanAli615/python-devops.git'
            }
        }

        stage('Python Environment') {
            steps {
                sh '''
                    python3 -m venv .venv-ci
                    .venv-ci/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Run Python Tests') {
            steps {
                sh '.venv-ci/bin/pytest -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build \
                      -t ${IMAGE_NAME}:${BUILD_NUMBER} \
                      -t ${IMAGE_NAME}:latest .
                '''
            }
        }

        stage('Verify Docker Image') {
            steps {
                sh 'docker images ${IMAGE_NAME}'
                sh 'docker image inspect ${IMAGE_NAME}:latest'
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: Python tests passed and Docker image built!'
        }

        failure {
            echo 'FAILED: Check the Jenkins console output.'
        }
    }
}

