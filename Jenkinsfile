pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo '📥 Récupération du code depuis GitHub...'
                git branch: 'main', url: 'https://github.com/ANAS-BCHAIKER/preditionMeteo.github.io-.git'
            }
        }

        stage('Build') {
            steps {
                echo '🔧 Étape de build...'
                sh 'echo "Aucun build nécessaire, projet statique."'
            }
        }

        stage('Test') {
            steps {
                echo '🧪 Étape de test...'
                sh 'echo "Pas de tests pour ce projet, mais Jenkins vérifie les fichiers."'
                sh 'ls -l'
            }
        }

        stage('Package') {
            steps {
                echo '📦 Création d’un ZIP du projet...'
                sh 'zip -r meteo_site.zip .'
            }
        }

        stage('Deploy') {
            steps {
                echo '🚀 Déploiement (simulation)...'
                sh 'echo "Déploiement GitHub Pages déjà automatique."'
            }
        }

    }
}
