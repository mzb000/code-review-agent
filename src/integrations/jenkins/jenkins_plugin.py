class JenkinsPlugin:
    def __init__(self):
        self.name = "ai-code-review-jenkins"

    def get_pipeline_script(self) -> str:
        return """
pipeline {
    agent any
    stages {
        stage('AI Code Review') {
            steps {
                script {
                    sh 'ai-code-review --path . --format sarif --output report.sarif'
                }
            }
        }
        stage('Publish Results') {
            steps {
                publishHTML target: [reportDir: 'data/reports', reportFiles: '*.html']
            }
        }
    }
}
"""
