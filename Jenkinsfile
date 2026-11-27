pipeline {
    agent any
    triggers { pollSCM('* * * * *') }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Build Docker Image') {
            steps { bat 'docker build -t flask-app:latest .' }
        }
        stage('Deploy Container') {
            steps {
                bat 'docker rm -f flask-app || exit /b 0'
                bat 'docker run -d --name flask-app -p 5000:5000 flask-app:latest'
            }
        }
    }
}
