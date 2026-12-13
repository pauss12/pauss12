#!/usr/bin/env python3
"""Rellena la sección "Últimos proyectos" del README con tus repos más recientes.

    python3 update_projects.py            # usa la API pública de GitHub
    GITHUB_TOKEN=... python3 update_projects.py   # (opcional) más límite de peticiones

Reemplaza lo que haya entre <!-- PROJECTS:START --> y <!-- PROJECTS:END -->.
Solo usa la librería estándar de Python.
"""

import json
import os
import re
import urllib.request

USER = "pauss12"
README = "README.md"
LIMIT = 6
SKIP = {USER, "descarga"}  # repos que no quieres que salgan

# Descripción por defecto para repos que no tienen una en GitHub.
FALLBACK = {
    "42_trascendence": "Online Battleship (ft_transcendence): real-time 1v1 and AI, with Django, TypeScript and Docker.",
    "42_Inception": "Docker Compose infrastructure: NGINX + TLS, WordPress and MariaDB in their own containers.",
    "42_WEBSERVER": "HTTP/1.1 server in C++98 with non-blocking I/O, CGI and NGINX-style configuration.",
    "42_CPP": "C++ modules: OOP, inheritance, polymorphism, templates and STL.",
    "42_PHILOSOPHERS": "The dining philosophers problem with threads, mutexes and synchronisation.",
    "42_NetPractice": "Networking exercises: IP addressing, subnetting and routing tables.",
    "42_CUB3D": "3D raycasting engine in the style of the first shooters, in C with MiniLibX.",
    "EXAM_RANK04": "Preparation for the 42 rank 04 exam.",
    "Minishell": "My own shell in C: parser, pipes, redirections, environment variables and signals.",
    "42_PIPEX": "Recreation of shell pipes with fork, pipe and dup2.",
    "42_PUSH_SWAP": "Sorting with two stacks and as few operations as possible.",
    "42_SO_LONG": "2D game in C with MiniLibX.",
    "42_LIBFT": "My own C library, the base of all my 42 projects.",
    "42_PRINTF": "Reimplementation of printf with variadic functions.",
    "42_GET_NEXT_LINE": "Reading a file descriptor line by line with a static buffer.",
    "Android_Studio": "Android apps in Kotlin.",
    "Web_Servidor": "Server-side web development with JavaScript and Node.js.",
    "Utad_Web": "Web project with HTML and CSS.",
}

START, END = "<!-- PROJECTS:START -->", "<!-- PROJECTS:END -->"


def fetch_repos():
    url = "https://api.github.com/users/%s/repos?per_page=100&sort=pushed" % USER
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "%s-readme" % USER}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
        return json.load(r)


def render(repos):
    rows = ["| Project | Description | Language | Updated |", "|---|---|---|---|"]
    for r in repos:
        desc = (r.get("description") or FALLBACK.get(r["name"], "")).replace("|", "\\|")
        rows.append("| [**%s**](%s) | %s | `%s` | %s |" % (
            r["name"], r["html_url"], desc, r.get("language") or "—", r["pushed_at"][:10]))
    return "\n".join(rows)


def main():
    repos = [r for r in fetch_repos()
             if not r["fork"] and not r["archived"] and r["name"] not in SKIP]
    repos.sort(key=lambda r: r["pushed_at"], reverse=True)
    table = render(repos[:LIMIT])

    with open(README, encoding="utf-8") as f:
        text = f.read()
    new = re.sub(re.escape(START) + ".*?" + re.escape(END),
                 lambda _: "%s\n%s\n%s" % (START, table, END), text, flags=re.S)
    if new != text:
        with open(README, "w", encoding="utf-8") as f:
            f.write(new)
        print("README actualizado")
    else:
        print("Sin cambios")


if __name__ == "__main__":
    main()
