
pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    environment {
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
                bat 'docker compose build'
            }
        }

        stage('Start MySQL') {
            steps {
                bat '''
                    docker compose up -d db

                    for /L %%i in (1,1,40) do (
                        docker compose exec -T db mysqladmin ping -h 127.0.0.1 -uroot -proot_password_change_me --silent >NUL 2>&1
                        if not errorlevel 1 exit /b 0
                        timeout /t 3 /nobreak >NUL
                    )

                    echo MySQL failed to become ready.
                    docker compose logs db
                    exit /b 1
                '''
            }
        }

        stage('Prepare Test Database') {
            steps {
                bat '''
                    docker compose exec -T db mysql -uroot -proot_password_change_me -e "CREATE DATABASE IF NOT EXISTS campus_notes_test; GRANT ALL PRIVILEGES ON campus_notes_test.* TO 'campus_user'@'%%'; FLUSH PRIVILEGES;"
                '''
            }
        }

        stage('Unit Tests') {
            steps {
                bat '''
                    docker compose run --rm --no-deps -v "%WORKSPACE%:/app" -e TEST_DATABASE_URL=sqlite:// web python -m pytest tests/unit -v --junitxml=/app/unit-test-results.xml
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
                    docker compose run --rm -v "%WORKSPACE%:/app" -e TEST_DATABASE_URL=mysql+pymysql://campus_user:campus_password@db:3306/campus_notes_test web python -m pytest tests/integration -v --junitxml=/app/integration-test-results.xml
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
            bat 'docker compose down -v --remove-orphans'
        }

        success {
            echo 'Campus-notes: Build and all automated tests completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check the failed stage and console output.'
        }
    }
}
