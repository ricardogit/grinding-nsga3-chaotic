# Guía Completa para Obtener el DOI del Repositorio

Esta guía te llevará paso a paso desde la creación del repositorio hasta la obtención del DOI en Zenodo.

---

## 📋 REQUISITOS PREVIOS

1. Tener una cuenta de **GitHub** (https://github.com)
2. Tener una cuenta de **Zenodo** (https://zenodo.org) - puedes usar login con GitHub

---

## 🚀 PASO 1: Inicializar el Repositorio Git Localmente

Abre una terminal en el directorio del proyecto:

```bash
cd /mnt/c/Workspace/grinding
```

### 1.1 Inicializar repositorio Git

```bash
git init
```

### 1.2 Configurar tu usuario de Git (si es la primera vez)

```bash
git config --global user.name "Alexis Cordoves"
git config --global user.email "alexis.cordoves@ute.edu.ec"
```

### 1.3 Agregar todos los archivos al staging

```bash
git add .
```

### 1.4 Crear el primer commit

```bash
git commit -m "Initial release: Chaotic NSGA-III for surface grinding optimization

Authors:
- Ricardo Lorenzo Avila Rondon (Universidad Autónoma de Coahuila, México)
- Alexis Cordoves Garcia (Universidad UTE, Ecuador)

Associated manuscript: JAMT-D-26-01476
Submitted to The International Journal of Advanced Manufacturing Technology (Springer)"
```

---

## 🌐 PASO 2: Crear Repositorio en GitHub

### 2.1 Ve a GitHub y crea un nuevo repositorio

1. Ingresa a https://github.com
2. Click en el botón **"+"** (arriba a la derecha)
3. Selecciona **"New repository"**
4. Completa la información:
   - **Repository name:** `grinding-nsga3-chaotic`
   - **Description:** "Chaotic Map-Enhanced NSGA-III Algorithm for Surface Grinding Optimization - JAMT-D-26-01476"
   - **Visibility:** Público (Public)
   - **NO marques** "Initialize this repository with a README"
5. Click en **"Create repository"**

### 2.2 Conecta tu repositorio local con GitHub

```bash
# Cambia YOUR_USERNAME por tu usuario de GitHub
git remote add origin https://github.com/YOUR_USERNAME/grinding-nsga3-chaotic.git

# Renombra la rama a main
git branch -M main

# Sube los archivos
git push -u origin main
```

---

## 🔗 PASO 3: Conectar GitHub con Zenodo

### 3.1 Inicia sesión en Zenodo

1. Ve a https://zenodo.org
2. Click en **"Log in"** (arriba a la derecha)
3. Selecciona **"Sign in with GitHub"**
4. Autoriza a Zenodo para acceder a tu cuenta de GitHub

### 3.2 Activa tu repositorio en Zenodo

1. Click en tu nombre (arriba a la derecha) → **"Settings"**
2. En el menú lateral, click en **"GitHub"**
3. Verás una lista de tus repositorios de GitHub
4. Busca `grinding-nsga3-chaotic` y activa el **switch** (debe quedar en azul/ON)
5. Esto permite que Zenodo "escuche" los releases de tu repositorio

---

## 📦 PASO 4: Crear un Release en GitHub

Los releases en GitHub son los que Zenodo usa para crear el DOI.

### 4.1 Crear el release

1. Ve a tu repositorio en GitHub: `https://github.com/YOUR_USERNAME/grinding-nsga3-chaotic`
2. Click en **"Releases"** (lado derecho, bajo "About")
3. Click en **"Create a new release"**
4. Completa la información:
   - **Tag version:** `v1.0.0`
   - **Release title:** `Initial Release v1.0.0`
   - **Description:**
   ```
   Initial release of the chaotic map-enhanced NSGA-III algorithm
   for surface grinding optimization.

   Authors:
   - Ricardo Lorenzo Avila Rondon (Universidad Autónoma de Coahuila, México)
   - Alexis Cordoves Garcia (Universidad UTE, Ecuador)

   Associated manuscript: JAMT-D-26-01476
   Submitted to The International Journal of Advanced Manufacturing Technology (Springer)
   ```
5. Click en **"Publish release"**

---

## ✨ PASO 5: Zenodo Generará el DOI Automáticamente

### 5.1 Verifica que Zenodo haya procesado el release

1. Ve a https://zenodo.org
2. Click en **"Uploads"** (en el menú superior)
3. Deberías ver tu repositorio con el release que acabas de crear
4. Zenodo habrá creado automáticamente un **DOI provisional**

### 5.2 Editar los metadatos en Zenodo

1. Click en el upload de tu repositorio
2. Click en **"Edit"** (lápiz)
3. Verifica y completa los metadatos:

   **Creators (Autores):**
   ```
   Lorenzo Avila Rondon, Ricardo
   Affiliation: Universidad Autónoma de Coahuila, México
   
   Cordoves Garcia, Alexis
   Affiliation: Universidad UTE, Ecuador
   ```

   **Publication date:** 2026

   **Publication type:** Software

   **License:** MIT License

   **Keywords:** 
   ```
   NSGA-III, Chaotic Maps, Multi-Objective Optimization, 
   Surface Grinding, Evolutionary Algorithms, Metaheuristics
   ```

   **Related identifier:** (opcional)
   - Relation: Is part of
   - Identifier: JAMT-D-26-01476
   - Scheme: Other
   - Resource: Manuscript ID

4. Click en **"Save"**

### 5.3 Publicar el DOI

1. Después de guardar, click en **"Publish"**
2. Zenodo te mostrará el **DOI final** (ej: `10.5281/zenodo.1234567`)
3. ¡Este DOI es permanente y citable!

---

## 📝 PASO 6: Actualizar el README con el DOI

### 6.1 Reemplaza el placeholder en README.md

Cambia esta línea:
```markdown
[![DOI](https://zenodo.org/badge/DOI/YOUR_ZENODO_DOI.svg)](https://doi.org/YOUR_ZENODO_DOI)
```

Por el DOI real:
```markdown
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.1234567.svg)](https://doi.org/10.5281/zenodo.1234567)
```

### 6.2 Actualiza el manuscrito

En la sección **"Availability of Data and Materials"** de tu manuscrito, agrega:

```
Availability of Data and Materials

The source code implementing the chaotic map-enhanced NSGA-III algorithm, 
along with the datasets generated and analyzed during this study, are 
publicly available in the Zenodo repository at 
https://doi.org/10.5281/zenodo.1234567. 
The repository is maintained by the authors under the MIT License.
```

### 6.3 Sube los cambios a GitHub

```bash
git add README.md
git commit -m "Update README with Zenodo DOI"
git push origin main
```

---

## 🔄 ACTUALIZACIONES FUTURAS

Si necesitas actualizar el código:

### Para una actualización menor (bug fixes):
```bash
# En GitHub: crear release con tag v1.0.1
```

### Para una actualización mayor (nuevas características):
```bash
# En GitHub: crear release con tag v1.1.0 o v2.0.0
```

Cada nuevo release generará un **nuevo DOI** en Zenodo, pero también mantendrá un DOI para la versión anterior.

---

## 📊 RESUMEN DE ENLACES IMPORTANTES

| Recurso | URL |
|---------|-----|
| GitHub | https://github.com |
| Zenodo | https://zenodo.org |
| Tu repositorio | https://github.com/YOUR_USERNAME/grinding-nsga3-chaotic |
| Tu DOI | https://doi.org/10.5281/zenodo.XXXXXXX |

---

## ⚠️ NOTAS IMPORTANTES

1. **El DOI se crea al publicar un release**, no al subir código
2. **Una vez publicado, el DOI es permanente** y no se puede eliminar
3. **Cada release tiene su propio DOI** (v1.0.0, v1.0.1, etc.)
4. **Los metadatos en Zenodo deben coincidir** con los del manuscrito
5. **Asegúrate de que el repositorio sea PÚBLICO** para que cualquiera pueda acceder

---

## 🆘 SOLUCIÓN DE PROBLEMAS

### El release no aparece en Zenodo
- Verifica que el switch del repositorio esté activado en Zenodo Settings → GitHub
- Espera unos minutos (puede tardar hasta 15 minutos)
- Intenta hacer un nuevo release

### Error al hacer push a GitHub
- Verifica que el nombre del repositorio sea correcto
- Asegúrate de tener permisos de escritura
- Si usas autenticación de dos factores, usa un token personal en lugar de contraseña

### El DOI no funciona
- Los DOI de Zenodo pueden tardar unos minutos en activarse
- Verifica que hayas hecho click en "Publish" en Zenodo

---

## 📧 CONTACTO PARA AYUDA

- **Soporte de GitHub:** https://support.github.com
- **Soporte de Zenodo:** https://zenodo.org/support
- **Corresponding Author:** alexis.cordoves@ute.edu.ec

---

**Última actualización:** Marzo 28, 2026
