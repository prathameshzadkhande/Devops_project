pipeline {
    agent any

    environment {
        APP_SERVER_USER = 'ec2-user'
        APP_SERVER_IP = '172.31.13.160'
        IMAGE_NAME = 'flask-cicd-app'
        CONTAINER_NAME = 'flask-app'
    }

    stages {
        stage('Checkoute'){
            steps {
                checkout scm
            }
    }

        stage('Build Docker Image'){
            steps {
                sh "docker build -t ${IMAGE_NAME}:${BUILD_NUMBER} -t ${IMAGE_NAME}:latest ." 
            }
        }

        stage('Deploy to App Server'){
            steps {
                sh """
                docker save ${IMAGE_NAME}:latest | gzip > ${IMAGE_NAME}.tar.gz
                    scp -i /var/lib/jenkins/.ssh/id_ed25519 -o StrictHostKeyChecking=no ${IMAGE_NAME}.tar.gz ${APP_SERVER_USER}@${APP_SERVER_IP}:/tmp/
                    ssh -i /var/lib/jenkins/.ssh/id_ed25519 -o StrictHostKeyChecking=no ${APP_SERVER_USER}@${APP_SERVER_IP} '
                        gunzip -c /tmp/${IMAGE_NAME}.tar.gz | docker load
                        docker stop ${CONTAINER_NAME} || true
                        docker rm ${CONTAINER_NAME} || true
                        docker run -d --name ${CONTAINER_NAME} --restart unless-stopped -p 5000:5000 ${IMAGE_NAME}:latest
                        rm -f /tmp/${IMAGE_NAME}.tar.gz
                    '
                    rm -f ${IMAGE_NAME}.tar.gz
                """
            }
        }
}
}