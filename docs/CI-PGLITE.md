# Paso de CI pendiente: PGlite

Para que el APK incluya el ejecutor de SQL (PGlite) y el CI pruebe la calificación por resultado, agrega
estos dos pasos a `.github/workflows/build-apk.yml`, justo después del paso **Descargar Pyodide**
(y antes de «Permisos del manifiesto»):

```yaml
      # El ejecutor de SQL (PGlite = PostgreSQL en WebAssembly) tampoco está en el repo.
      - name: Descargar PGlite
        run: bash tools/descargar_pglite.sh

      # Prueba de escritorio de la calificación por resultado (usa Node, ya instalado).
      - name: Probar la calificación de SQL
        run: node tools/sql_curso/probar_pglite.mjs
```

Este cambio no está en la rama `sql-curso-completo` porque se subió con un token sin el permiso `workflow`
(GitHub rechaza cualquier commit que toque `.github/workflows/` en ese caso). Sin estos pasos la app
compila igual, pero sin los archivos pesados de PGlite: los ejercicios de SQL se comparan solo por texto.
