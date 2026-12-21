pipeline {
    agent any

    environment {
        DOCKERHUB_USER  = 'prathameshzadkhande'
        IMAGE_NAME      = "${DOCKERHUB_USER}/flask-cicd-app"
        CONTAINER_NAME  = 'flask-app'
        APP_SERVER_USER = 'ec2-user'
        APP_SERVER_IP   = '172.31.13.160'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh "docker build -t ${IMAGE_NAME}:${BUILD_NUMBER} -t ${IMAGE_NAME}:latest ."
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DH_USER',
                    passwordVariable: 'DH_PASS'
                )]) {
                    sh """
                        echo "\$DH_PASS" | docker login -u "\$DH_USER" --password-stdin
                        docker push ${IMAGE_NAME}:${BUILD_NUMBER}
                        docker push ${IMAGE_NAME}:latest
                        docker logout
                    """
                }
            }
        }

        stage('Deploy to App Server') {
            steps {
                sh """
                    ssh -i /var/lib/jenkins/.ssh/id_ed25519 -o StrictHostKeyChecking=no ${APP_SERVER_USER}@${APP_SERVER_IP} '
                        docker pull ${IMAGE_NAME}:latest
                        docker stop ${CONTAINER_NAME} || true
                        docker rm ${CONTAINER_NAME} || true
                        docker run -d --name ${CONTAINER_NAME} --restart unless-stopped -p 5000:5000 ${IMAGE_NAME}:latest
                        docker image prune -f
                    '
                """
            }
        }
    }

    post {
        always {
            sh "docker rmi ${IMAGE_NAME}:${BUILD_NUMBER} || true"
        }
    }
}