
pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    environment {
        DOCKER_COMPOSE = 'C:\\Users\\USER\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker-compose.exe'
        TEST_DATABASE_URL = 'mysql+pymysql://campus_user:campus_password@db:3306/campus_notes_test'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                bat '"%DOCKER_COMPOSE%" build'
            }
        }

        stage('Start MySQL') {
            steps {
                bat '"%DOCKER_COMPOSE%" up -d --wait --wait-timeout 120 db'
            }
        }

        stage('Prepare Test Database') {
            steps {
                bat '''
                    "%DOCKER_COMPOSE%" exec -T db mysql -uroot -proot_password_change_me -e "CREATE DATABASE IF NOT EXISTS campus_notes_test; GRANT ALL PRIVILEGES ON campus_notes_test.* TO 'campus_user'@'%%'; FLUSH PRIVILEGES;"
                '''
            }
        }

        stage('Unit Tests') {
            steps {
                bat '''
                    "%DOCKER_COMPOSE%" run --rm --no-deps -v "%WORKSPACE%:/app" -e TEST_DATABASE_URL=sqlite:// web python -m pytest tests/unit -v --junitxml=/app/unit-test-results.xml
                '''
            }
            post {
                always {
                    junit allowEmptyResults: true, testResults: 'unit-test-results.xml'
                }
            }
        }

        stage('Integration Tests') {
            steps {
                bat '''
                    "%DOCKER_COMPOSE%" run --rm -v "%WORKSPACE%:/app" -e TEST_DATABASE_URL=mysql+pymysql://campus_user:campus_password@db:3306/campus_notes_test web python -m pytest tests/integration -v --junitxml=/app/integration-test-results.xml
                '''
            }
            post {
                always {
                    junit allowEmptyResults: true, testResults: 'integration-test-results.xml'
                }
            }
        }
    }

    post {
        always {
            bat '"%DOCKER_COMPOSE%" down -v --remove-orphans'
        }

        success {
            echo 'Campus-notes: Build and all automated tests completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check the failed stage and console output.'
        }
    }
}
