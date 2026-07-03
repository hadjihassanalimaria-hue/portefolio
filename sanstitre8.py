# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 14:45:05 2026

@author: Etudiant
"""

<html lang="fr" data-theme="light">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Portfolio Développeur</title>
    <link rel="stylesheet" href="../CSS/style.css">
</head>
<body>

    <header>
        <div class="nav-container">
            <h2>Damien.dev</h2>
            <button id="theme-toggle" class="btn-theme">🌓 Changer de thème</button>
        </div>
    </header>

    <main class="portfolio-container">
        <section class="hero">
            <h1>Bienvenue sur mon Portfolio</h1>
            <p>Développeur Python & technologies Web.</p>
            <a href="../Maquette_Portfolio_Damien.pdf" download class="btn-download">📄 Télécharger mon CV (PDF)</a>
        </section>

        <section class="projects">
            <h2>📂 Mes Projets</h2>
            <div class="project-grid">
                <div class="project-card">
                    <h3>Projet 1 : Algorithmes Backend Python</h3>
                    <p>Développement de scripts d'automatisation et de logique de données.</p>
                </div>
                <div class="project-card">
                    <h3>Projet 2 : Interface Web Responsive</h3>
                    <p>Création d'un site moderne s'adaptant parfaitement aux mobiles et ordinateurs.</p>
                </div>
            </div>
        </section>
    </main>

    <script>
        const toggleButton = document.getElementById('theme-toggle');
        toggleButton.addEventListener('click', () => {
            let currentTheme = document.documentElement.getAttribute('data-theme');
            if (currentTheme === 'dark') {
                document.documentElement.setAttribute('data-theme', 'light');
            } else {
                document.documentElement.setAttribute('data-theme', 'dark');
            }
        });
    </scrip
