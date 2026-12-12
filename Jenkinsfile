
pipeline {
    agent any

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

        stage('Build Information') {
            steps {
                echo 'Python application tests completed successfully!'
            }
        }
    }

    post {
        success {
            echo 'CI PIPELINE SUCCESSFUL!'
        }
        failure {
            echo 'CI PIPELINE FAILED. Check the console output.'
        }
    }
}
