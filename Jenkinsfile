pipeline {
    agent any
    environment {
        TEST_DATABASE_URL = 'mysql+pymysql://campus_user:campus_password@db:3306/campus_notes'
    }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Build Docker Image') {
            steps { sh 'docker compose build' }
        }
        stage('Start MySQL') {
            steps {
                sh '''
                    docker compose up -d db
                    for i in $(seq 1 40); do
                      STATUS=$(docker inspect --format='{{.State.Health.Status}}' campus-notes-db 2>/dev/null || true)
                      if [ "$STATUS" = "healthy" ]; then exit 0; fi
                      sleep 3
                    done
                    docker compose logs db
                    exit 1
                '''
            }
        }
        stage('Unit Tests') {
            steps {
                sh 'docker compose run --rm -e TEST_DATABASE_URL=sqlite:// web pytest -m "not integration" --junitxml=unit-test-results.xml'
            }
            post {
                always { junit allowEmptyResults: true, testResults: 'unit-test-results.xml' }
            }
        }
        stage('Integration Tests') {
            steps {
                sh 'docker compose run --rm -e TEST_DATABASE_URL="$TEST_DATABASE_URL" web pytest -m integration --junitxml=integration-test-results.xml'
            }
            post {
                always { junit allowEmptyResults: true, testResults: 'integration-test-results.xml' }
            }
        }
    }
    post {
        always { sh 'docker compose down -v || true' }
        success { echo 'Campus-notes build and automated tests completed successfully.' }
        failure { echo 'Pipeline failed. Review stage logs and test reports.' }
    }
}
