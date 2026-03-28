#!/bin/bash

# Script de Inicialización para Repositorio Grinding NSGA-III
# Autores: Ricardo Lorenzo Avila Rondon & Alexis Cordoves Garcia
# Universidad Autónoma de Coahuila, México & Universidad UTE, Ecuador

echo "=============================================="
echo "  Inicialización de Repositorio Grinding"
echo "  JAMT-D-26-01476"
echo "=============================================="
echo ""

# Verificar si Git está instalado
if ! command -v git &> /dev/null; then
    echo "❌ Git no está instalado. Por favor instálalo primero."
    exit 1
fi
echo "✓ Git está instalado"

# Verificar si ya está inicializado
if [ -d ".git" ]; then
    echo "⚠️  El repositorio Git ya está inicializado"
    echo ""
    read -p "¿Quieres continuar de todos modos? (s/n): " response
    if [[ "$response" != "s" ]]; then
        exit 0
    fi
fi

# Inicializar repositorio
echo ""
echo "📦 Inicializando repositorio Git..."
git init

# Configurar usuario (opcional)
echo ""
echo "👤 Configuración de usuario de Git:"
read -p "¿Quieres configurar tu nombre de usuario? (s/n): " config_name
if [[ "$config_name" == "s" ]]; then
    read -p "Nombre: " git_name
    git config --global user.name "$git_name"
fi

read -p "¿Quieres configurar tu email? (s/n): " config_email
if [[ "$config_email" == "s" ]]; then
    read -p "Email: " git_email
    git config --global user.email "$git_email"
fi

# Agregar archivos
echo ""
echo "📂 Agregando archivos al repositorio..."
git add .

# Crear commit
echo ""
echo "💾 Creando commit inicial..."
git commit -m "Initial release: Chaotic NSGA-III for surface grinding optimization

Authors:
- Ricardo Lorenzo Avila Rondon (Universidad Autónoma de Coahuila, México)
- Alexis Cordoves Garcia (Universidad UTE, Ecuador)

Associated manuscript: JAMT-D-26-01476
Submitted to The International Journal of Advanced Manufacturing Technology (Springer)"

# Mostrar instrucciones para GitHub
echo ""
echo "=============================================="
echo "  ✅ Repositorio inicializado exitosamente"
echo "=============================================="
echo ""
echo "📋 SIGUIENTES PASOS:"
echo ""
echo "1. Crea un repositorio en GitHub:"
echo "   - Ve a: https://github.com/new"
echo "   - Nombre: grinding-nsga3-chaotic"
echo "   - Visibilidad: Público"
echo "   - NO inicialices con README"
echo ""
echo "2. Conecta tu repositorio local con GitHub:"
echo "   (Reemplaza YOUR_USERNAME con tu usuario de GitHub)"
echo ""
echo "   git remote add origin https://github.com/YOUR_USERNAME/grinding-nsga3-chaotic.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "3. Sigue las instrucciones en DOI_INSTRUCTIONS.md"
echo "   para obtener el DOI en Zenodo"
echo ""
echo "=============================================="
echo ""
