# Catálogo digital · E.M. Company

Catálogo de sillas de oficina de [@em.companyrd](https://www.instagram.com/em.companyrd/), armado con los productos, precios, fotos y datos de contacto publicados en su Instagram.

- `index.html` / `catalogo-em-companyrd.html`: la página lista para abrir (un solo archivo, con las fotos incluidas).
- `build/catalogo.src.html`: la fuente editable. Los productos están en la lista `PRODUCTOS`.
- `img/`: fotos de los productos y logo.
- `build/build.py`: genera la página final a partir de la fuente y las fotos.

Para regenerar después de un cambio:

```
python build/build.py
```
