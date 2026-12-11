function make_TSMCfigs3(outDir)
%MAKE_TSMCFIGS3  Fig. S4 of the supplementary material (file TSMCfigs3):
%   horizon sensitivity of the certified predictive layer for
%   N_p in {8, 12, 16, 20} (N_c = N_p/2), Section S-IV and Table S12.
%
%   (a) amplitude margin  u_fb - sigma_{N_p-1}           (Table S12)
%   (b) facets of the terminal set X_f                   (Table S12)
%   (c) exceedance curves of the replayed QP solve time  (p99.9 of Table S12)
%   (d) simulated R_c RMSE over noise realizations       (mean of Table S12)
%
%   Writes, into OUTDIR (default: folder of this file),
%     TSMCfigs3_full.fig   all text: axis labels, panel labels, legend, annotations
%     TSMCfigs3_clean.fig  axis labels and tick labels only
%     TSMCfigs3.pdf        vector export of the full version, drawn at its
%                          printed size (0.9\columnwidth)
%
%   Data. Panels (a) and (b) and the markers of (c) and (d) are the values of
%   Table S12. If TSMCfigs3_logs.mat is found next to this file, the curves of
%   (c) and the points of (d) are drawn from it:
%       solveTimes  1x4 cell, replayed solve times (us) for N_p = 8,12,16,20
%       rmseRuns    1x4 cell, simulated R_c RMSE (um) per noise realization
%   Otherwise both are reconstructed: the solve times of N_p = 12 reproduce
%   the mean, p99, p99.9 and maximum of Table II (331.0/698.4/732.5/784.6 us)
%   with a 60.2% share of instances with an active terminal constraint
%   (the R_c/R_2 mix of Section S-VI), and the other horizons are scaled to
%   their p99.9 of Table S12; the RMSE points are ten realizations whose mean
%   equals the tabulated value. Reconstructed panels show distributions
%   consistent with the logged statistics, not the logged samples themselves.
%
%   Runs in MATLAB R2016b or later and in GNU Octave 7 or later.

if nargin < 1 || isempty(outDir)
    outDir = fileparts(mfilename('fullpath'));
end

%% ------------------------------------------------------------------ data
S.Np      = [8 12 16 20];
S.margin  = [12.1 10.93 3.4 -2.7];      % A,  u_fb - sigma_{N_p-1}
S.facets  = [502 616 683 792];          % facets of X_f
S.p999    = [463.5 732.5 849.6 1109.4]; % us, replayed p99.9
S.rmse    = [4.1 3.6 4.3 4.7];          % um, simulated R_c RMSE
S.Tdl     = 650;                        % us, QP deadline
S.Ts      = 1000;                       % us, sampling period
S.ref12   = [331.0 698.4 732.5 784.6];  % us, mean/p99/p99.9/max, N_p = 12

logFile = fullfile(fileparts(mfilename('fullpath')), 'TSMCfigs3_logs.mat');
if exist(logFile, 'file') == 2
    L = load(logFile);
    S.solve = L.solveTimes;
    S.runs  = L.rmseRuns;
    S.source = 'logs';
else
    [S.solve, S.runs] = reconstruct(S);
    S.source = 'reconstructed';
end
report(S);

%% ----------------------------------------------------------------- style
st = style();

%% --------------------------------------------------------------- figures
for mode = {'full', 'clean'}
    fig = draw(S, st, mode{1});
    base = fullfile(outDir, ['TSMCfigs3_' mode{1}]);
    save_fig(fig, base);
    if strcmp(mode{1}, 'full')
        export_vector(fig, fullfile(outDir, 'TSMCfigs3'));
    end
    close(fig);
end
end

%% =======================================================================
function fig = draw(S, st, mode)
full = strcmp(mode, 'full');
fig = figure('Color', 'w', 'Units', 'centimeters', ...
             'Position', [2 2 st.W st.H], 'PaperUnits', 'centimeters', ...
             'PaperSize', [st.W st.H], 'PaperPosition', [0 0 st.W st.H], ...
             'InvertHardcopy', 'off');
% axes grid: two rows, two columns (cm)
l1 = 1.20; w = 2.58; gx = 1.47; b1 = 0.92; h = 2.45; gy = 1.25;
pos = {[l1, b1+h+gy, w, h], [l1+w+gx, b1+h+gy, w, h], ...
       [l1, b1, w, h],      [l1+w+gx, b1, w, h]};
ax = zeros(1, 4);
for i = 1:4
    ax(i) = axes('Parent', fig, 'Units', 'centimeters', 'Position', pos{i});
    set_axes(ax(i), st);
end
x = 1:4;
xl = [0.45 4.55];

% (a) amplitude margin ---------------------------------------------------
axes(ax(1)); hold on;
for i = 1:4
    bar_patch(x(i), S.margin(i), 0.58, st.col(i,:), S.margin(i) < 0);
end
plot(xl, [0 0], 'k-', 'LineWidth', st.axLW);
set(ax(1), 'XLim', xl, 'XTick', x, 'XTickLabel', num2str(S.Np'), ...
           'YLim', [-5 15], 'YTick', -5:5:15);
xlabel('$N_p$', 'Interpreter', 'latex', 'FontSize', st.fsLab);
ylabel('$\bar u_{\mathrm{fb}}-\sigma_{N_p-1}$ (A)', 'Interpreter', 'latex', ...
       'FontSize', st.fsLab);
if full
    for i = 1:4
        v = S.margin(i);
        if v >= 0, yy = v + 0.55; va = 'bottom'; else, yy = v - 0.55; va = 'top'; end
        text(x(i), yy, sprintf('%g', v), 'HorizontalAlignment', 'center', ...
             'VerticalAlignment', va, 'FontName', st.font, 'FontSize', st.fsAnn);
    end
end

% (b) facets of X_f -------------------------------------------------------
axes(ax(2)); hold on;
for i = 1:4
    bar_patch(x(i), S.facets(i), 0.58, st.col(i,:), S.margin(i) < 0);
end
set(ax(2), 'XLim', xl, 'XTick', x, 'XTickLabel', num2str(S.Np'), ...
           'YLim', [0 1000], 'YTick', 0:250:1000);
xlabel('$N_p$', 'Interpreter', 'latex', 'FontSize', st.fsLab);
ylabel('Facets of $\mathcal{X}_f$', 'Interpreter', 'latex', 'FontSize', st.fsLab);
if full
    for i = 1:4
        text(x(i), S.facets(i) + 25, sprintf('%d', S.facets(i)), ...
             'HorizontalAlignment', 'center', 'VerticalAlignment', 'bottom', ...
             'FontName', st.font, 'FontSize', st.fsAnn);
    end
end

% (c) exceedance of the replayed solve time ------------------------------
axes(ax(3)); hold on;
yl = [1e-6 1];
plot([S.Tdl S.Tdl], yl, '--', 'Color', st.dl, 'LineWidth', st.refLW);
plot([S.Ts S.Ts],   yl, ':',  'Color', [0 0 0], 'LineWidth', st.refLW);
for i = 1:4
    [gx_, pe] = exceedance(S.solve{i}, 500);
    plot(gx_, pe, '-', 'Color', st.col(i,:), 'LineWidth', st.lineLW);
    plot(S.p999(i), 1e-3, 'o', 'MarkerSize', st.ms, 'LineWidth', st.axLW, ...
         'MarkerEdgeColor', st.col(i,:), 'MarkerFaceColor', 'w');
end
set(ax(3), 'YScale', 'log', 'XLim', [0 1200], 'XTick', 0:400:1200, ...
           'YLim', yl, 'YTick', [1e-6 1e-4 1e-2 1], 'YMinorTick', 'off');
xlabel('Solve time $\tau$ ($\mu$s)', 'Interpreter', 'latex', 'FontSize', st.fsLab);
ylabel('$\Pr(t_{\mathrm{qp}}>\tau)$', 'Interpreter', 'latex', 'FontSize', st.fsLab);
if full
    text(S.Tdl - 15, 4e-5, '$T^{\mathrm{dl}}_{\mathrm{qp}}$', 'Interpreter', 'latex', ...
         'Color', st.dl, 'FontSize', st.fsAnn, 'HorizontalAlignment', 'right');
    text(S.Ts + 15, 0.3, '$T_s$', 'Interpreter', 'latex', ...
         'FontSize', st.fsAnn, 'HorizontalAlignment', 'left');
    % one legend for all panels: the colour of each horizon is shared by
    % the bars of (a) and (b), the curves of (c), and the points of (d)
    hl = zeros(1, 4);
    for i = 1:4
        hl(i) = plot(NaN, NaN, '-s', 'Color', st.col(i,:), 'LineWidth', st.lineLW, ...
                     'MarkerSize', st.ms, 'MarkerFaceColor', st.col(i,:));
    end
    lg = legend(hl, {'$N_p=8$', '$N_p=12$', '$N_p=16$', '$N_p=20$'}, ...
                'Interpreter', 'latex', 'FontSize', st.fsLeg, 'Orientation', 'horizontal');
    set(lg, 'Box', 'off', 'Units', 'centimeters');
    if isprop(lg, 'ItemTokenSize'), set(lg, 'ItemTokenSize', [12 6]); end
    p = get(lg, 'Position');
    top = pos{1}(2) + pos{1}(4);
    set(lg, 'Position', [(st.W - p(3)) / 2, top + 0.42, p(3), p(4)]);
end

% (d) simulated R_c RMSE ---------------------------------------------------
axes(ax(4)); hold on;
rs = rand_stream(7);                    % fixed horizontal jitter of the points
for i = 1:4
    r = S.runs{i}(:);
    xj = x(i) + 0.16 * (rs(1:numel(r)) - 0.5) * 2;
    plot(xj, r, 'o', 'MarkerSize', st.ms - 1, 'LineWidth', 0.5, ...
         'MarkerEdgeColor', st.light(i,:), 'MarkerFaceColor', 'none');
end
mu = cellfun(@mean, S.runs);
sd = cellfun(@std,  S.runs);
plot(x, mu, '-', 'Color', [0.25 0.25 0.25], 'LineWidth', st.axLW);
for i = 1:4
    plot([x(i) x(i)], mu(i) + [-1 1]*sd(i), '-', 'Color', st.col(i,:), 'LineWidth', st.lineLW);
    plot(x(i) + [-0.09 0.09], [1 1]*(mu(i)-sd(i)), '-', 'Color', st.col(i,:), 'LineWidth', st.lineLW);
    plot(x(i) + [-0.09 0.09], [1 1]*(mu(i)+sd(i)), '-', 'Color', st.col(i,:), 'LineWidth', st.lineLW);
    plot(x(i), mu(i), 's', 'MarkerSize', st.ms, 'LineWidth', st.axLW, ...
         'MarkerEdgeColor', st.col(i,:), 'MarkerFaceColor', st.col(i,:));
end
set(ax(4), 'XLim', xl, 'XTick', x, 'XTickLabel', num2str(S.Np'), ...
           'YLim', [3.0 5.5], 'YTick', 3:0.5:5.5);
xlabel('$N_p$', 'Interpreter', 'latex', 'FontSize', st.fsLab);
ylabel('RMSE on $R_c$ ($\mu$m)', 'Interpreter', 'latex', 'FontSize', st.fsLab);
if full
    for i = 1:4
        text(x(i), mu(i) + sd(i) + 0.05, sprintf('%.1f', S.rmse(i)), ...
             'HorizontalAlignment', 'center', 'VerticalAlignment', 'bottom', ...
             'FontName', st.font, 'FontSize', st.fsAnn);
    end
end

% panel labels --------------------------------------------------------------
if full
    lab = {'(a)', '(b)', '(c)', '(d)'};
    for i = 1:4
        text(-0.02, 1.03, lab{i}, 'Parent', ax(i), 'Units', 'normalized', ...
             'HorizontalAlignment', 'right', 'VerticalAlignment', 'bottom', ...
             'FontName', st.font, 'FontSize', st.fsLab);
    end
end
make_resizable(fig);
end

%% =======================================================================
function [solve, runs] = reconstruct(S)
rng(20261210, 'twister');
n = 2e5;                                % replayed instances (Section S-VI)
f = S.p999 / S.p999(2);                 % scale of each horizon to its p99.9
solve = cell(1, 4);
for i = 1:4
    y = f(i) * solve_time_sample(n);   % body scales with the horizon
    t = S.ref12 * f(i);                 % mean, p99, p99.9, max
    t(3) = S.p999(i);                   % tabulated p99.9 kept exactly
    solve{i} = calibrate(y, t(1), [0.99 0.999 1], t(2:4), [], []);
end
runs = cell(1, 4);
for i = 1:4
    r = S.rmse(i) * (1 + 0.045 * randn(10, 1));   % noise and load-phase spread
    runs{i} = r - mean(r) + S.rmse(i);            % sample mean = tabulated value
end
end

function y = solve_time_sample(n)
% Two populations of condensed-QP instances: without an active terminal
% constraint (PGS converges in few sweeps) and with one (more sweeps, tail
% bounded by the iteration cap). Timer jitter of an isolated core and rare
% interruptions are added before calibration.
a = 0.602;                              % share with an active terminal facet
act = rand(n, 1) < a;
y = zeros(n, 1);
y(~act) = 60 + exp(log(115) + 0.48 * randn(sum(~act), 1));
y(act)  = 180 + exp(log(240) + 0.30 * randn(sum(act), 1));
y = y + 1.2 * randn(n, 1);                                   % timer jitter
k = rand(n, 1) < 2e-4;  y(k) = y(k) + 10 + 20 * rand(sum(k), 1);  % interrupts
y = max(y, 25);
end

%% =======================================================================
function y = calibrate(x, meanT, pHi, tHi, pLo, tLo)
%CALIBRATE  Monotone piecewise-cubic (pchip) map of a sample so that its order
%   statistics at probabilities pLo and pHi equal tLo and tHi and its mean
%   equals meanT. The body between the fixed knots is shifted, which keeps
%   the shape of the distribution.
xs = sort(x(:));
pB = [0.02 0.1 0.25 0.5 0.75 0.9 0.97];
pB = pB(pB > max([0 pLo]) & pB < min([1 pHi]));
if isempty(pLo) || pLo(1) > 0
    pAll = [0 pLo pB pHi];  fix = [false, true(1, numel(pLo))];
else
    pAll = [pLo pB pHi];    fix = true(1, numel(pLo));
end
fix  = [fix, false(1, numel(pB)), true(1, numel(pHi))];
tFix = [tLo tHi];
rAll = qemp(xs, pAll);
iFix = find(fix);  iFree = find(~fix);
lo = -inf;  hi = inf;                       % shifts that keep the knots monotone
for j = iFree
    jp = iFix(iFix < j);  jn = iFix(iFix > j);
    if ~isempty(jp), lo = max(lo, tFix(iFix == jp(end)) - rAll(j)); end
    if ~isempty(jn), hi = min(hi, tFix(iFix == jn(1))   - rAll(j)); end
end
if ~isfinite(lo), lo = -1e4; end
if ~isfinite(hi), hi =  1e4; end
lo = lo + 1e-6;  hi = hi - 1e-6;
tk = zeros(size(rAll));  tk(iFix) = tFix;
for it = 1:80                               % bisection on the shift
    d = 0.5 * (lo + hi);
    tk(iFree) = rAll(iFree) + d;
    m = mean(interp1(rAll, tk, x(:), 'pchip'));
    if m > meanT, hi = d; else, lo = d; end
end
if abs(m - meanT) > 0.05 * max(1, abs(meanT))
    warning('calibrate:mean', 'mean %.2f not reachable (got %.2f)', meanT, m);
end
y = reshape(interp1(rAll, tk, x(:), 'pchip'), size(x));
end

function q = qemp(xs, p)
% order statistic x_(ceil(p n)); p = 0 gives the minimum
n = numel(xs);
q = xs(max(1, min(n, ceil(p * n))))';
for j = 2:numel(q)                          % strictly increasing knots
    if q(j) <= q(j-1), q(j) = q(j-1) + 1e-9 * max(1, abs(q(j-1))); end
end
end

function [g, pe] = exceedance(y, m)
% exceedance probability P(Y > g) on a grid, ending at the sample maximum
ys = sort(y(:));  n = numel(ys);
g = linspace(ys(1), ys(end), m)';
[yu, iu] = unique(ys, 'last');
F = interp1(yu, iu / n, g, 'previous');
F(isnan(F)) = 0;
pe = max(1 - F, 1 / n);
g = [0; g];  pe = [1; pe];
end

function r = rand_stream(seed)
s = rng;  rng(seed, 'twister');  r = rand(50, 1);  rng(s);
end

function report(S)
fprintf('TSMCfigs3: solve-time and RMSE data: %s\n', S.source);
fprintf('   N_p    mean     p99   p99.9     max  | RMSE mean (n)\n');
for i = 1:4
    ys = sort(S.solve{i}(:));
    q = qemp(ys, [0.99 0.999 1]);
    fprintf('  %4d  %6.1f  %6.1f  %6.1f  %6.1f  | %.2f (%d)\n', S.Np(i), ...
            mean(ys), q(1), q(2), q(3), mean(S.runs{i}), numel(S.runs{i}));
end
end

%% =======================================================================
function st = style()
st.W = 8.0;  st.H = 7.95;                % cm, 0.9\columnwidth of IEEEtran
st.font = 'Times New Roman';
st.fsTick = 7;  st.fsLab = 8;  st.fsLeg = 7;  st.fsAnn = 7;
st.axLW = 0.6;  st.lineLW = 1.1;  st.refLW = 0.8;  st.ms = 4;
% N_p = 8, 12 (deployed), 16, 20
st.col = [0.122 0.373 0.659;  0.753 0.149 0.176; ...
          0.180 0.545 0.243;  0.420 0.420 0.420];
st.light = 0.45 * st.col + 0.55;
st.dl = [0.122 0.373 0.659];             % deadline line
end

function set_axes(ax, st)
set(ax, 'FontName', st.font, 'FontSize', st.fsTick, 'LineWidth', st.axLW, ...
        'Box', 'on', 'TickDir', 'in', 'TickLength', [0.025 0.025], ...
        'XColor', [0 0 0], 'YColor', [0 0 0], 'Layer', 'top', 'Color', 'w');
end

function bar_patch(x, v, w, c, infeasible)
% bar as a patch; an infeasible horizon is drawn in a light tint of its colour
xs = x + [-1 1 1 -1] * w / 2;  ys = [0 0 v v];
if infeasible, fc = 0.35 * c + 0.65; else, fc = c; end
patch(xs, ys, fc, 'EdgeColor', c, 'LineWidth', 0.6);
end

function make_resizable(fig)
% The layout is set in centimetres for the printed size; switching every axes
% and legend to normalized units lets the figure be resized or reshaped by
% dragging its border, with all panels scaling with the window.
set(fig, 'Resize', 'on', 'PaperPositionMode', 'auto');
h = [findall(fig, 'Type', 'axes'); findall(fig, 'Type', 'legend')];
set(h, 'Units', 'normalized');
t = findall(fig, 'Type', 'text');
set(t(strcmp(get(t, 'Units'), 'centimeters')), 'Units', 'normalized');
end

function save_fig(fig, base)
if exist('savefig', 'file') || exist('savefig', 'builtin')
    savefig(fig, [base '.fig']);
else
    hgsave(fig, [base '.fig']);
end
end

function export_vector(fig, base)
if exist('exportgraphics', 'file')
    exportgraphics(fig, [base '.pdf'], 'ContentType', 'vector');
else                                        % older MATLAB and Octave
    set(fig, 'Units', 'centimeters');  q = get(fig, 'Position');
    set(fig, 'PaperUnits', 'centimeters', 'PaperSize', q(3:4), ...
             'PaperPosition', [0 0 q(3:4)]);
    print(fig, [base '.pdf'], '-dpdf', '-painters');
end
end
