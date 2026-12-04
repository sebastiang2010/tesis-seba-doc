% Figuras y comprobaciones de la magnitud de merito arteriolar del capitulo 5.
% Ejecutar desde la raiz del proyecto: run('scripts/figuras_ntcp_arteriolar.m')
carpetaProyecto = fileparts(fileparts(mfilename('fullpath')));
carpetaImagenes = fullfile(carpetaProyecto, 'imagenes');
pesos = [1/2 1/2 0 0 0 0 0;
         1/2 0 0 0 3/8 0 1/8;
         0 0 0 1 0 0 0;
         0 0 0 0 0 0 1];
escenarios = {'1/12', '6/16', '3/6', '6/6'};
colores = [0.086 0.306 0.431;
           0.745 0.439 0.188;
           0.137 0.459 0.404;
           0.522 0.231 0.392];
extraInputs = {'interpreter','latex','fontsize',14};

% La convolucion y la enumeracion de los 64 estados deben coincidir.
pares = [0.8 0.1; 0.4 0.4; 0 0; 1 1; 1 0; 0 1];
for modelo = 1:4
    assert(abs(sum(pesos(modelo, :)) - 1) < 1e-13);
    for caso = 1:size(pares, 1)
        pc = pares(caso, 1);
        ps = pares(caso, 2);
        p = probabilidadesDano(pesos(modelo, :), pc, ps);
        porEnumeracion = enumerarEstados(pesos(modelo, :), pc, ps);
        assert(max(abs(p - porEnumeracion)) < 1e-13);
        assert(abs(sum(p) - 1) < 1e-13);
        assert(all(p >= -1e-14) && all(diff(colas(p)) <= 1e-13));
        if pc == ps
            binomial = arrayfun(@(k) nchoosek(6,k) * pc^k * (1-pc)^(6-k), 0:6);
            assert(max(abs(p - binomial)) < 1e-13);
        end
    end
    fprintf('%s: P(K=6) = %.10g\n', escenarios{modelo}, ...
        probabilidadesDano(pesos(modelo, :), 0.8, 0.1) * [0 0 0 0 0 0 1]');
end

dosis = [5.5 0.9] * 10;
bed = dosis .* (1 + (2.5 / (64.2 + 2.5)) * dosis / 3);
probabilidad = respuestaArteriolar(bed, 60, 3);
pEjemplo = probabilidadesDano(pesos(3, :), probabilidad(1), probabilidad(2));
colaEjemplo = colas(pEjemplo);
fprintf('Ejemplo 3/6: Tf(r=3) = %.10g; W = %.10g\n', ...
    colaEjemplo(3), respuestaOrgano(colaEjemplo(3)));

% Respuesta arteriolar y del organo.
figura = figure('Visible','on','Color','w','Units','centimeters', ...
    'Position',[2 2 21 9]);
mosaico = tiledlayout(figura, 1, 2, 'TileSpacing','compact', 'Padding','compact');
eje = nexttile(mosaico);
b = linspace(0, 160, 401);
b50 = [60 45 75 60];
pendiente = [3 3 3 2];
estilos = {'-', '--', '-.', ':'};
hold(eje, 'on');
for i = 1:4
    plot(eje, b, respuestaArteriolar(b, b50(i), pendiente(i)), ...
        'Color', colores(i, :), 'LineStyle', estilos{i}, 'LineWidth', 1.3, ...
        'DisplayName', sprintf('$B_{50,A}=%d$ Gy, $n_A=%d$', b50(i), pendiente(i)));
end
xlim(eje, [0 160]); ylim(eje, [0 1.02]);
xlabel(eje, 'BED arteriolar (Gy)', extraInputs{:});
ylabel(eje, 'Probabilidad de falla', extraInputs{:});
title(eje, 'a) Arteriola', extraInputs{:});
legend(eje, 'Location','southeast', 'Interpreter','latex', 'FontSize',14);
set(eje, 'TickLabelInterpreter','latex', 'FontSize',14);
eje = nexttile(mosaico);
t = linspace(0, 1, 401);
plot(eje, t, respuestaOrgano(t), 'Color', colores(1, :), 'LineWidth',1.3);
hold(eje, 'on');
plot(eje, 0.4, 0.5, 'o', 'Color',colores(2, :), ...
    'MarkerFaceColor',colores(2, :));
text(eje, 0.43, 0.43, '$(0.40,\,0.50)$', 'Interpreter','latex','FontSize',14);
xlim(eje, [0 1]); ylim(eje, [0 1.02]);
xlabel(eje, 'Lobulillos con falla / total', extraInputs{:});
ylabel(eje, 'Respuesta del tejido', extraInputs{:});
title(eje, 'b) Tejido sano', extraInputs{:});
set(eje, 'TickLabelInterpreter','latex', 'FontSize',14);
exportgraphics(figura, fullfile(carpetaImagenes,'ntcp_respuestas.pdf'), ...
    'ContentType','vector');
%close(figura);

% Distribucion y probabilidad de perdida funcional para los cuatro modelos.
figura = figure('Visible','on','Color','w','Units','centimeters', ...
    'Position',[2 2 21 9]);
mosaico = tiledlayout(figura, 1, 2, 'TileSpacing','compact', 'Padding','compact');
ejeDistribucion = nexttile(mosaico);
ejeColas = nexttile(mosaico);
hold(ejeDistribucion, 'on');
hold(ejeColas, 'on');
marcadores = {'o','s','^','d'};
for i = 1:4
    p = probabilidadesDano(pesos(i, :), 0.8, 0.1);
    bar(ejeDistribucion, (0:6) + (i-2.5)*0.18, p, 0.18, ...
        'FaceColor',colores(i, :), 'EdgeColor','none', ...
        'DisplayName',escenarios{i});
    semilogy(ejeColas, 1:6, colas(p), 'Color',colores(i, :), ...
        'Marker',marcadores{i}, 'LineWidth',1.3, ...
        'DisplayName',escenarios{i});
end
xlim(ejeDistribucion, [-0.6 6.6]);
xticks(ejeDistribucion, 0:6);
xlabel(ejeDistribucion, 'Arteriolas con falla, $k$', extraInputs{:});
ylabel(ejeDistribucion, '$P(K=k)$', extraInputs{:});
title(ejeDistribucion, 'a) Estados de falla', extraInputs{:});
set(ejeDistribucion, 'TickLabelInterpreter','latex', 'FontSize',14);
xlim(ejeColas, [1 6]); xticks(ejeColas, 1:6);
set(ejeColas, 'YScale','log');
ylim(ejeColas, [1e-8 1]);
xlabel(ejeColas, 'Umbral de falla, $r$', extraInputs{:});
ylabel(ejeColas, '$P(K\geq r)$', extraInputs{:});
title(ejeColas, 'b) Falla lobulillar', extraInputs{:});
legend(ejeColas, 'Location','southwest', ...
    'Interpreter','latex', 'FontSize',14);
set(ejeColas, 'TickLabelInterpreter','latex', 'FontSize',14);
exportgraphics(figura, fullfile(carpetaImagenes,'ntcp_combinatoria.pdf'), ...
    'ContentType','vector');
%close(figura);

% Esquema de posiciones. El recuento periodico completo figura en la tabla.
figura = figure('Visible','on','Color','w','Units','centimeters', ...
    'Position',[2 2 21 12]);
mosaico = tiledlayout(figura, 2, 3, 'TileSpacing','compact', 'Padding','compact');
angulos = (0:5) * pi / 3;
hexagono = [cos(angulos(:)), sin(angulos(:))];
eje = nexttile(mosaico);
centros = [0 0; 1.5 sqrt(3)/2; 1.5 -sqrt(3)/2];
hold(eje, 'on');
for i = 1:3
    patch(eje, hexagono(:,1)+centros(i,1), ...
        hexagono(:,2)+centros(i,2), [0.91 0.94 0.95], ...
        'EdgeColor',colores(1,:), 'LineWidth',1.2);
end
plot(eje, 1, 0, 'o', 'Color',colores(2,:), ...
    'MarkerFaceColor',colores(2,:),'MarkerSize',7);
title(eje, '1/12', extraInputs{:});
xlim(eje, [-1.2 2.7]); ylim(eje, [-1.87 1.87]);
axis(eje, 'equal', 'off');

ocupaciones = {[1 3 5], 1:6, [], [1 2 4 5], 1:6};
titulos = {'3/6', '6/6', '6/16, sin fuentes', ...
    '6/16, con fuentes', '6/16, con fuentes'};
for panel = 1:5
    eje = nexttile(mosaico);
    patch(eje, hexagono(:,1), hexagono(:,2), [0.91 0.94 0.95], ...
        'EdgeColor',colores(1,:), 'LineWidth',1.2);
    hold(eje, 'on');
    for pos = 1:6
        relleno = [1 1 1];
        if ismember(pos, ocupaciones{panel})
            relleno = colores(2,:);
        end
        plot(eje, hexagono(pos,1), hexagono(pos,2), 'o', ...
            'MarkerFaceColor',relleno, 'MarkerEdgeColor',colores(1,:), ...
            'MarkerSize',6);
    end
    text(eje, 0, 0, sprintf('$j=%d$', numel(ocupaciones{panel})), ...
        'HorizontalAlignment','center','VerticalAlignment','middle', ...
        'Interpreter','latex','FontSize',14);
    title(eje, titulos{panel}, extraInputs{:});
    xlim(eje, [-1.35 1.35]); ylim(eje, [-1.12 1.12]);
    axis(eje, 'equal', 'off');
end
exportgraphics(figura, fullfile(carpetaImagenes,'ntcp_geometria.pdf'), ...
    'ContentType','vector');
%close(figura);

function p = probabilidadesDano(pesos, pc, ps)
    p = zeros(1, 7);
    for j = 0:6
        if pesos(j+1) == 0
            continue
        end
        coeficientes = 1;
        for arteriola = 1:6
            riesgo = ps;
            if arteriola <= j
                riesgo = pc;
            end
            coeficientes = conv(coeficientes, [1-riesgo riesgo]);
        end
        p = p + pesos(j+1) * coeficientes;
    end
end

function p = enumerarEstados(pesos, pc, ps)
    p = zeros(1, 7);
    for j = 0:6
        if pesos(j+1) == 0
            continue
        end
        riesgos = [pc*ones(1,j), ps*ones(1,6-j)];
        for estado = 0:63
            fallas = logical(bitget(estado, 1:6));
            peso = prod(riesgos(fallas)) * prod(1-riesgos(~fallas));
            p(sum(fallas)+1) = p(sum(fallas)+1) + pesos(j+1) * peso;
        end
    end
end

function p = colas(probabilidades)
    p = fliplr(cumsum(fliplr(probabilidades)));
    p = p(2:end);
end

function p = respuestaArteriolar(bed, b50, pendiente)
    p = bed.^pendiente ./ (bed.^pendiente + b50^pendiente);
end

function p = respuestaOrgano(fraccion)
    p = fraccion.^8.29 ./ (fraccion.^8.29 + 0.4^8.29);
end
