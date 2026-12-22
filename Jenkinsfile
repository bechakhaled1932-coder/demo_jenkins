pipeline {
    agent any
    triggers { pollSCM("H/2 * * * *") }

    stages {
        stage('Install') {
            steps {
                sh 'python3 -m venv .venv'
                sh '.venv/bin/pip install -r requirements.txt'
            }
        }
        stage('Test') {
            steps {
                sh '.venv/bin/python -m pytest -v'
            }
        }
        stage('Build') {
            steps {
                sh 'docker build --network host -t demo-api:$BUILD_NUMBER .'
            }
        }
        stage('Deploy') {
            steps {
                sh 'docker rm -f demo-api || true'
                withCredentials([string(credentialsId: 'api-token', variable: 'API_TOKEN')]) {
                    sh 'docker run -d --name demo-api -e API_TOKEN -p 127.0.0.1:8000:8000 demo-api:$BUILD_NUMBER'
                }
                sh 'sleep 5'
                sh '''docker exec demo-api python -c "import urllib.request; print(urllib.request.urlopen('http://localhost:8000').read())"'''
            }
        }
    }
}
