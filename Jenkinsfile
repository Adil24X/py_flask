pipeline {
    agent any

    environment {
        IMAGE_NAME = 'devops-web-app'
        CONTAINER_NAME = 'devops-web-app'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Validate') {
            steps {
                sh 'python3 -m py_compile app.py'
                sh 'docker --version'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t ${IMAGE_NAME}:${BUILD_NUMBER} .'
            }
        }

        stage('Deploy Application') {
            steps {
                sh '''
                docker rm -f ${CONTAINER_NAME} || true

                docker run -d \
                --name ${CONTAINER_NAME} \
                --restart unless-stopped \
                -p 5000:5000 \
                -e APP_ENV=production \
                ${IMAGE_NAME}:${BUILD_NUMBER}
                '''
            }
        }

        stage('Health Check') {
            steps {
                sh '''
                for i in $(seq 1 15); do
                    if curl -fsS http://localhost:5000/health; then
                        exit 0
                    fi
                    sleep 2
                done

                echo "Application health check failed"
                docker logs ${CONTAINER_NAME}
                exit 1
                '''
            }
        }
    }

    post {
        success {
            echo 'Application deployed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check Jenkins logs.'
        }
    }
}
