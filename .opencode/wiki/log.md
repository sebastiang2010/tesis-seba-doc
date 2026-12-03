# Log del wiki

## [2026-12-02] seed | Análisis NTCP Walrand + integración 3Dosim
- Revisión de `tmp/ntcp_warland_.m` contra `base_conocimiento/Mejores/J Nucl Med-2014-Walrand-1317-22.md`: la forma reducida (Eqs. 8–10) está correctamente implementada; TD50 hígado completo ≈ 38 Gy (resina, 0.05 kBq) y ≈ 64 Gy (vidrio, 2.5 kBq).
- Documentado el gap: el script no implementa la cadena completa (Eq. 7 Pf con bed50=93.8 Gy a α/β=2.5 Gy, τ½=2.52 h; Eq. 3 Tf; Eq. 4 NTCP(Tf)).
- Creadas [[concepts/ntcp-walrand-modelo]] y [[concepts/ntcp-3dosim-integracion]] con las tres vías de integración y sus restricciones.

## [2026-12-02] update | correcciones por revision externa + plan de implementacion

Revision externa verificada contra el OCR del paper (linea 317, convencion 1=+, 2=-): Eq.10 es gamma=-13.7Vf^2+30.6Vf-8.41; el script tmp/ntcp_warland_.m tenia el signo + erroneo. Jerarquia lobulillar corregida a bed_lob=max(min_j BED_trïadas, BED_parenquima, BED_vena); T_f normalizado sobre todo el higado no tumoral; ponderacion p_g^(M) por escenario documentada. Paginas concepts/ntcp-walrand-modelo y concepts/ntcp-3dosim-integracion actualizadas; quirk 9306d9df corregido. Plan de implementacion generado en tmp/ntcp_walrand_3dosim_plan.md (M1/M2/M3, pruebas con valores esperados, decisiones abiertas D1-D4).
