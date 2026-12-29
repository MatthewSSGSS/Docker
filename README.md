# Un tablero de datos dentro de Docker

Práctica de la universidad para aprender a empaquetar una app, de modo que abra igual en cualquier computador o servidor.

![Vista del tablero](figuras/tablero.png)

El tablero es sencillo a propósito y usa **200 registros simulados**. Lo importante es el empaquetado:

- Las dependencias se instalan antes de copiar el código, para que Docker no las descargue otra vez con cada cambio.
- La app corre con un usuario sin permisos de administrador.
- Docker revisa cada cierto tiempo que la app siga respondiendo.

## Cómo abrirlo

```bash
docker build -t tablero .
docker run --rm -p 8501:8501 tablero
```

Luego entra a <http://localhost:8501>. Sin Docker: `pip install -r requirements.txt` y `streamlit run app.py`.

**Herramientas:** Docker, Streamlit, Plotly, pandas.

---

*In English: a small Streamlit dashboard packaged with Docker, using simulated data.*
