# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 14:47:53 2026

@author: Etudiant
"""



/* Couleurs du Mode Clair */
:root {
    --bg-color: #f8fafc;
    --text-color: #0f172a;
    --card-bg: #ffffff;
    --accent-color: #38bdf8;
    --border-color: #e2e8f0;
}

/* Couleurs du Mode Sombre */
[data-theme="dark"] {
    --bg-color: #0f172a;
    --text-color: #f1f5f9;
    --card-bg: #1e293b;
    --border-color: #334155;
}

body {
    background-color: var(--bg-color);
    color: var(--text-color);
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    margin: 0;
    padding: 0;
    transition: background 0.3s, color 0.3s;
}

.nav-container {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 20px 40px;
    background-color: var(--card-bg);
    border-bottom: 1px solid var(--border-color);
}

.portfolio-container {
    max-width: 900px;
    margin: 40px auto;
    padding: 0 20px;
}

.hero {
    text-align: center;
    padding: 40px 20px;
    background-color: var(--card-bg);
    border-radius: 12px;
    border: 1px solid var(--border-color);
    margin-bottom: 30px;
}

.btn-theme, .btn-download {
    background-color: #0284c7;
    color: white;
    border: none;
    padding: 12px 24px;
    border-radius: 30px;
    cursor: pointer;
    font-weight: bold;
    text-decoration: none;
    display: inline-block;
}

.btn-theme:hover, .btn-download:hover {
    background-color: var(--accent-color);
}

.project-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 20px;
    margin-top: 20px;
}

.project-card {
    background-color: var(--card-bg);
    border: 1px solid var(--border-color);
    padding: 24px;
    border-radius: 8px;
}

/* Responsive pour mobile */
@media (max-width: 600px) {
    .nav-container {
        flex-direction: column;
        gap: 15px;
    }
}
