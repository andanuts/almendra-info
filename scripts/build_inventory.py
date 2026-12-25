import json, os, re, html
SRC = "/home/claude/almendra"
OUT = "/home/claude/almendra-site"
posts = [
 # id, date (UTC from feed), old path, new path (None = same), rubrica, title, tags, description, source file
 ("V001","2026-11-30T13:43:58Z","2026/11/cosecha-de-almendra-202627-en-espana.html","2026/11/cosecha-almendra-2026-27-espana.html","produccion-y-cosecha","Cosecha de almendra 2026/27 en España: récord de 462.673 t y claves para el mercado",["Campaña 2026/27","Comercio exterior","MAPA","Mercado","Producción"],"Cosecha de almendra 2026/27 en España: previsión récord del MAPA de 462.673 t en cáscara, regiones, superficie, comercio exterior y precios.",None),
 ("F02","2026-11-30T17:38:09Z","2026/11/lonjas-almendra-espana-cotizaciones.html",None,"mercado-y-precios","Lonjas de la almendra en España: cómo funcionan y cómo leer sus cotizaciones",["Lonjas","Cotizaciones","Precios","Mercado","Guías"],"Guía de las lonjas de la almendra en España: Reus, Mercamurcia, Albacete, Ebro, Tortosa y Córdoba. Cómo leer sus cotizaciones.","F02_lonjas.html"),
 ("F01","2026-12-01T11:04:23Z","2026/12/variedades-almendra-espana-guia.html",None,"variedades","Variedades de almendra en España: guía de Marcona, Largueta, Guara, Soleta, Belona y nuevas variedades",["Variedades","Guías","Marcona","Mejora genética","Producción"],"Guía de las variedades de almendra en España: Marcona, Largueta, Guara, Soleta, Belona, Vairo y Lauranne. Origen, floración y mercado.","F01_variedades.html"),
 ("F04","2026-12-02T09:42:01Z","2026/12/almendra-en-grano-o-en-cascara-como.html","2026/12/almendra-en-grano-o-en-cascara.html","produccion-y-cosecha","Almendra en grano o en cáscara: cómo leer las cifras de producción en España",["Guías","Producción","Estadísticas","Campaña 2026/27","MAPA"],"Grano o cáscara: por qué no coinciden las cifras de almendra en España. Coeficiente 3,30, rendimiento al partido y campaña 2026/27.",None),
 ("F03","2026-12-03T11:02:13Z","2026/12/normas-recepcion-almendra-espana.html",None,"calidad-y-normas","Normas de recepción de almendra en España: humedad, mezclas, gemelas y almendra amarga",["Normas","Calidad","Guías","Comercialización","Almendra en grano"],"Normas de recepción de almendra en España: humedad, mezclas, gemelas, trozo, almendra amarga y muestreo. Guía práctica 2024.","F03_normas.html"),
 ("V003","2026-12-04T10:39:15Z","2026/12/boletin-almendra-semana-49-2026.html",None,"boletin-semanal","Boletín semanal de la almendra (semana 49/2026): estabilidad en las lonjas y ligeros ajustes en Murcia",["Boletín semanal","Cotizaciones","Precios","Lonjas","Mercado"],"Precios de la almendra en las lonjas de Albacete, Murcia, Reus y Córdoba (semana 49/2026): Marcona, Largueta, Guara, Comuna y ecológica.",None),
 ("F07","2026-12-05T12:21:30Z","2026/12/almendra-ecologica-espana.html",None,"almendra-ecologica","Almendra ecológica en España: superficie, precios y mercado en 2026",["Almendra ecológica","Mercado","Precios","Producción","Guías"],"Almendra ecológica en España: superficie, regiones, precios en lonja y mercado. Por qué cotiza hasta 2,65 €/kg por encima de la convencional.",None),
 ("F06","2026-12-06T11:23:47Z","2026/12/quien-es-quien-sector-almendra-espana.html",None,"sector-y-guias","Quién es quién en el sector de la almendra en España: asociaciones, lonjas e investigación",["Guías","Sector","Asociaciones","Comercialización","Investigación"],"Quién es quién en la almendra española: Almendrave, AEOFRUSE, Descalmendra, cooperativas, AEPAEC, INC, lonjas y centros de investigación.",None),
 ("F05","2026-12-07T10:06:17Z","2026/12/produccion-almendra-comunidades-autonomas.html",None,"produccion-y-cosecha","Mapa de la producción de almendra en España por comunidades autónomas (campaña 2026/27)",["Producción","Comunidades autónomas","Cosecha 2026/27","Guías","Estadísticas"],"Producción de almendra por comunidad autónoma en España: superficie, cosecha 2025/26, previsión 2026/27, rendimientos y rasgos de cada zona.","F05_regiones.html"),
 ("F09","2026-12-08T10:29:37Z","2026/12/calendario-campana-almendra.html",None,"produccion-y-cosecha","Calendario de la campaña de la almendra en España: de la floración a la venta",["Guías","Campaña","Floración","Cosecha","Mercado"],"Calendario de la almendra en España: floración, heladas, cosecha, descascarado, estimaciones de cosecha y momentos clave del mercado.","F09_calendario.html"),
 ("V017","2026-12-22T10:19:38Z","2026/12/boletin-semanal-de-la-almendra-semana.html","2026/12/boletin-almendra-semana-51-2026.html","boletin-semanal","Boletín semanal de la almendra – semana 51 (2026): calma navideña en las lonjas y primer descenso de las exportaciones de California",["Boletín semanal","Cotizaciones","Lonjas","Precios","California"],"Cotizaciones de la almendra, semana 51 de 2026: Albacete, Reus, Córdoba y Murcia estables; informe de noviembre de California y exportaciones.","V017_boletin_s51.html"),
 ("F08","2026-12-22T23:28:26Z","2026/12/almendra-espanola-y-californiana.html",None,"variedades","Almendra española y californiana: diferencias de producción, variedades, calidad y mercado",["Guías","California","Mercado","Variedades","Comercio exterior"],"Almendra española vs californiana: producción 2026, rendimientos, secano y regadío, variedades, calidad, precios y mercados de exportación.","F08_espana_california.html"),
 ("F10","2026-12-23T10:16:06Z","2026/12/exportar-almendra-espanola-destinos.html",None,"comercio-exterior","Exportar almendra española: destinos, cifras y requisitos (campaña 2025/26)",["Comercio exterior","Exportación","Guías","Mercado","China"],"Exportación de almendra española: cifras 2025/26, principales destinos (Alemania, Italia, Francia), terceros países, China y requisitos sanitarios.","F10_exportar.html"),
 ("F11","2026-12-23T23:23:23Z","2026/12/calibres-y-clasificacion-de-la-almendra.html",None,"calidad-y-normas","Calibres y clasificación de la almendra en grano: cómo se mide la calidad en España y en California",["Guías","Calidad","Calibres","Comercialización","California"],"Calibres y calidades de la almendra en grano: milímetros en España, granos por onza y grados USDA en California, norma CEPE y tolerancias.","F11_calibres.html"),
 ("F12","2026-12-24T07:59:06Z","2026/12/almendra-amarga-que-es-por-que-se.html",None,"calidad-y-normas","Almendra amarga: qué es, por qué se rechazan los lotes y cómo se detecta",["Calidad","Normas","Comercialización","Guías","Investigación"],"Almendra amarga en España: origen genético, rechazo de lotes, tolerancia cero, límite UE de 35 mg/kg de ácido cianhídrico y detección NIRS.","../almendra-site/content/drafts/F12_almendra_amarga.html"),
 ("F13","2026-12-25T08:10:00Z","2026/12/glosario-de-la-almendra-los-terminos.html",None,"sector-y-guias","Glosario de la almendra: los términos clave del sector en España",["Guías","Glosario","Variedades","Calidad","Mercado"],"Glosario de la almendra en España: Comuna, Marcona, calibre, rendimiento al partido, lonja, escandallo, carry-in y otros términos clave.","../almendra-site/content/drafts/F13_glosario.html"),
]
rubricas = {
 "mercado-y-precios":"Mercado y precios","boletin-semanal":"Boletín semanal","produccion-y-cosecha":"Producción y cosecha",
 "variedades":"Variedades","calidad-y-normas":"Calidad y normas","comercio-exterior":"Comercio exterior",
 "almendra-ecologica":"Almendra ecológica","sector-y-guias":"Sector y guías"}
import shutil; shutil.rmtree(f"{OUT}/content/posts",ignore_errors=True); os.makedirs(f"{OUT}/content/posts", exist_ok=True)
manifest, missing, redirects = [], [], []
def y(s): return '"' + s.replace('\\','\\\\').replace('"','\\"') + '"'
for pid,date,old,new,rub,title,tags,desc,src in posts:
    path = new or old
    slug = os.path.basename(path).replace(".html","")
    rec = dict(id=pid,date=date,title=title,rubrica=rub,rubricaNombre=rubricas[rub],tags=tags,description=desc,
               oldUrl=("https://www.almendra.info/"+old) if old.startswith("20") else old,
               url="https://www.almendra.info/"+path, source=src or "MANQUANT - à récupérer (export Blogger)")
    manifest.append(rec)
    if new and old.startswith("20"): redirects.append(f"/{old} /{new[:-5]} 301")
    if not src: missing.append(pid+" "+title); continue
    body = open(f"{SRC}/{src}",encoding="utf-8").read()
    links = re.findall(r'href="(https://www\.almendra\.info/[^"]+)"', body)
    fm = ["---",f"id: {pid}",f"title: {y(title)}",f"description: {y(desc)}",f"pubDate: {date}",
          f"rubrica: {rub}","tags: ["+", ".join(y(t) for t in tags)+"]",f"permalink: /{path}",
          "author: Med Adel","image: null","---",""]
    open(f"{OUT}/content/posts/{path.replace('/','-').replace('.html','')}.md","w",encoding="utf-8").write("\n".join(fm)+body.strip()+"\n")
json.dump(dict(rubricas=rubricas,posts=manifest),open(f"{OUT}/content/manifest.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
# Blogger-specific redirects
labelmap = {"Boletín semanal":"boletin-semanal","Cotizaciones":"mercado-y-precios","Lonjas":"mercado-y-precios","Precios":"mercado-y-precios","Mercado":"mercado-y-precios",
 "Variedades":"variedades","Marcona":"variedades","Mejora genética":"variedades","Calidad":"calidad-y-normas","Normas":"calidad-y-normas","Almendra en grano":"calidad-y-normas",
 "Comercio exterior":"comercio-exterior","Almendra ecológica":"almendra-ecologica","Producción":"produccion-y-cosecha","Cosecha":"produccion-y-cosecha","Cosecha 2026/27":"produccion-y-cosecha",
 "Campaña":"produccion-y-cosecha","Campaña 2026/27":"produccion-y-cosecha","Floración":"produccion-y-cosecha","Comunidades autónomas":"produccion-y-cosecha","Estadísticas":"produccion-y-cosecha","MAPA":"produccion-y-cosecha",
 "Sector":"sector-y-guias","Asociaciones":"sector-y-guias","Investigación":"sector-y-guias","Comercialización":"sector-y-guias","Guías":"sector-y-guias"}
from urllib.parse import quote
for lab,r in labelmap.items(): redirects.append(f"/search/label/{quote(lab)} /rubrica/{r} 301")
redirects += ["/feeds/posts/default /rss.xml 301","/feeds/posts/summary /rss.xml 301","/search /actualidad 302"]
os.makedirs(f"{OUT}/public",exist_ok=True)
open(f"{OUT}/public/_redirects","w").write("\n".join(redirects)+"\n")
print("posts:",len(manifest),"converted:",len(manifest)-len(missing)); print("missing:",*missing,sep="\n  ")
