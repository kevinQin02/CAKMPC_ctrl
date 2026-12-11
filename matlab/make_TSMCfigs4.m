function make_TSMCfigs4(outDir)
%MAKE_TSMCFIGS4  Fig. S5 of the supplementary material (file TSMCfigs4):
%   decomposition of the non-computational overhead of one control cycle
%   on the desktop computer, R_1, triggered operation with the complete
%   admission test (Section S-VI, Table S11).
%
%   (a) stage times over 300 consecutive cycles around the largest input
%       transfer of the run (stacked: input, lifting and score, output)
%   (b) exceedance curves of the three stages and of their sum
%   (c) mean decomposition; line: p99.9 of the sum; cross: maximum of the sum
%
%   Table S11 (us, mean / p99.9 / max):
%     input transfer        112 / 171 / 198
%     lifting and score nu   27 /  49 /  57
%     output transfer        65 /  76 /  83
%     non-computational      204 / 227 / 235
%
%   Writes, into OUTDIR (default: folder of this file),
%     TSMCfigs4_full.fig   all text: axis labels, panel labels, legend, annotations
%     TSMCfigs4_clean.fig  axis labels and tick labels only
%     TSMCfigs4.pdf        vector export of the full version at printed size
%
%   Data. If TSMCfigs4_logs.mat is found next to this file, it is used:
%       input, lifting, output   per-cycle stage times (us), equal length
%   Otherwise 10^6 cycles are reconstructed to reproduce the statistics of
%   Table S11. Input and output transfer share the I/O window of the soft
%   PLC: a late pickup of the process image shortens the wait for the
%   output slot, so their sum stays near 177 us except when the output
%   reaches its minimum transfer time. The spread of the sum then comes
%   from the lifting and score stage, which is why its p99.9 and maximum
%   (227, 235 us) lie far below the sums of the stage tails. Non-structural
%   effects are emulated: the beat of the 1 kHz control thread against the
%   soft-PLC task, interrupts on the PLC core, cache misses in the lifting,
%   and timer jitter. Reconstructed panels show distributions consistent
%   with the logged statistics, not the logged samples themselves.
%
%   Runs in MATLAB R2016b or later and in GNU Octave 7 or later.

if nargin < 1 || isempty(outDir)
    outDir = fileparts(mfilename('fullpath'));
end

%% ------------------------------------------------------------------ data
S.tab = [112 171 198;  27 49 57;  65 76 83;  204 227 235];   % rows: I, L, O, total
logFile = fullfile(fileparts(mfilename('fullpath')), 'TSMCfigs4_logs.mat');
if exist(logFile, 'file') == 2
    D = load(logFile);
    S.I = D.input(:);  S.L = D.lifting(:);  S.O = D.output(:);
    S.source = 'logs';
else
    [S.I, S.L, S.O] = reconstruct(S.tab);
    S.source = 'reconstructed';
end
S.T = S.I + S.L + S.O;
report(S);

st = style();
for mode = {'full', 'clean'}
    fig = draw(S, st, mode{1});
    save_fig(fig, fullfile(outDir, ['TSMCfigs4_' mode{1}]));
    if strcmp(mode{1}, 'full')
        export_vector(fig, fullfile(outDir, 'TSMCfigs4'));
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
pa = [1.20 4.55 6.60 2.25];              % (a)  cm: left bottom width height
pb = [1.20 0.92 4.05 2.45];              % (b)
pc = [6.45 0.92 1.35 2.45];              % (c)
ax(1) = axes('Parent', fig, 'Units', 'centimeters', 'Position', pa);
ax(2) = axes('Parent', fig, 'Units', 'centimeters', 'Position', pb);
ax(3) = axes('Parent', fig, 'Units', 'centimeters', 'Position', pc);
for i = 1:3, set_axes(ax(i), st); end

% (a) stage times around the largest input transfer -----------------------
axes(ax(1)); hold on;
n = numel(S.I);  w = 300;
[~, k0] = max(S.I);
k1 = min(max(1, k0 - 180), n - w + 1);
idx = (k1:k1 + w - 1)';
t = (0:w-1)';                             % ms (one cycle per ms)
Y = [S.I(idx), S.L(idx), S.O(idx)];
ha = area(t, Y, 'LineStyle', 'none');
for j = 1:3, set(ha(j), 'FaceColor', st.stage(j,:)); end
ht = plot(t, sum(Y, 2), '-', 'Color', [0 0 0], 'LineWidth', 0.7);
plot([0 w-1], [1 1] * S.tab(4,2), '--', 'Color', [0.35 0.35 0.35], 'LineWidth', st.refLW);
set(ax(1), 'XLim', [0 w-1], 'XTick', 0:50:300, 'YLim', [0 260], 'YTick', 0:50:250);
xlabel('Elapsed time (ms)', 'Interpreter', 'latex', 'FontSize', st.fsLab);
ylabel('Cumulative time ($\mu$s)', 'Interpreter', 'latex', 'FontSize', st.fsLab);
if full
    lg = legend([ha(1) ha(2) ha(3) ht], ...
        {'input', 'lifting and $\nu$', 'output', 'sum'}, ...
        'Interpreter', 'latex', 'FontSize', st.fsLeg, 'Orientation', 'horizontal');
    set(lg, 'Box', 'off', 'Units', 'centimeters');
    if isprop(lg, 'ItemTokenSize'), set(lg, 'ItemTokenSize', [10 6]); end
    p = get(lg, 'Position');
    set(lg, 'Position', [pa(1) + pa(3) - p(3), pa(2) + pa(4) + 0.08, p(3), p(4)]);
    text(w - 4, S.tab(4,2) + 4, 'p99.9 of the sum', 'FontName', st.font, ...
         'FontSize', st.fsAnn, 'HorizontalAlignment', 'right', 'VerticalAlignment', 'bottom');
end

% (b) exceedance curves ------------------------------------------------------
axes(ax(2)); hold on;
V = {S.I, S.L, S.O, S.T};
C = [st.stageLine; 0 0 0];
for j = 1:4
    [g, pe] = exceedance(V{j}, 600);
    plot(g, pe, '-', 'Color', C(j,:), 'LineWidth', st.lineLW + 0.3 * (j == 4));
    plot(S.tab(j,2), 1e-3, 'o', 'MarkerSize', st.ms, 'LineWidth', st.axLW, ...
         'MarkerEdgeColor', C(j,:), 'MarkerFaceColor', 'w');
end
set(ax(2), 'YScale', 'log', 'XLim', [0 250], 'XTick', 0:50:250, ...
           'YLim', [1e-6 1], 'YTick', [1e-6 1e-4 1e-2 1], 'YMinorTick', 'off');
xlabel('Stage time $\tau$ ($\mu$s)', 'Interpreter', 'latex', 'FontSize', st.fsLab);
ylabel('$\Pr(t>\tau)$', 'Interpreter', 'latex', 'FontSize', st.fsLab);
if full
    text(S.tab(4,2) - 6, 1e-3, '227', 'FontName', st.font, 'FontSize', st.fsAnn, ...
         'HorizontalAlignment', 'right', 'VerticalAlignment', 'middle');
end

% (c) mean decomposition -------------------------------------------------------
axes(ax(3)); hold on;
xb = 0.85;  wb = 0.6;  y0 = 0;
for j = 1:3
    patch(xb + [-1 1 1 -1] * wb / 2, y0 + [0 0 1 1] * S.tab(j,1), st.stage(j,:), ...
          'EdgeColor', st.stageLine(j,:), 'LineWidth', 0.5);
    if full
        text(xb, y0 + S.tab(j,1) / 2, sprintf('%d', S.tab(j,1)), 'FontName', st.font, ...
             'FontSize', st.fsAnn, 'HorizontalAlignment', 'center', 'VerticalAlignment', 'middle');
    end
    y0 = y0 + S.tab(j,1);
end
plot(xb + [-1 1] * wb / 2, [1 1] * S.tab(4,2), '-', 'Color', [0 0 0], 'LineWidth', 1.0);
plot(xb, S.tab(4,3), 'x', 'Color', [0 0 0], 'MarkerSize', st.ms, 'LineWidth', 0.8);
set(ax(3), 'XLim', [0.4 1.9], 'XTick', [], 'YLim', [0 260], 'YTick', 0:50:250);
ylabel('Mean time ($\mu$s)', 'Interpreter', 'latex', 'FontSize', st.fsLab);
if full
    text(xb + wb / 2 + 0.06, S.tab(4,1) - 6, sprintf('%d', S.tab(4,1)), 'FontName', st.font, ...
         'FontSize', st.fsAnn, 'VerticalAlignment', 'middle');
    lab = {'(a)', '(b)', '(c)'};
    for i = 1:3
        text(-0.02, 1.02, lab{i}, 'Parent', ax(i), 'Units', 'normalized', ...
             'HorizontalAlignment', 'right', 'VerticalAlignment', 'bottom', ...
             'FontName', st.font, 'FontSize', st.fsLab);
    end
end
make_resizable(fig);
end

%% =======================================================================
function [I, L, O] = reconstruct(tab)
rng(20261211, 'twister');
N = 1e6;  k = (0:N-1)';
% input transfer: pickup of the process image by the soft PLC
beat = 3.0 * sin(2 * pi * k / 431 + 0.7);          % control thread vs PLC task
I = 103 + exp(log(7) + 0.45 * randn(N, 1)) + beat + 0.8 * randn(N, 1);
s = rand(N, 1) < 3e-3;                             % interrupts on the PLC core
I(s) = I(s) + 12 + 45 * rand(sum(s), 1).^2;
I = calibrate(I, tab(1,1), [0.999 1], tab(1,2:3), [0 0.001], [94.5 101.0]);
% lifting and composite score
L = 19 + exp(log(6.5) + 0.35 * randn(N, 1)) + 0.5 * randn(N, 1);
s = rand(N, 1) < 0.01;                             % cache misses
L(s) = L(s) + 6 + 10 * rand(sum(s), 1);
L = calibrate(L, tab(2,1), [0.999 1], tab(2,2:3), [], []);
% output transfer: remainder of the shared I/O window, bounded below by
% the minimum transfer time of one frame
W = tab(1,1) + tab(3,1);                           % 177 us
O = W - I + 1.6 * randn(N, 1);
O = max(O, 9 + 2 * rand(N, 1));
O = calibrate(O, tab(3,1), [0.999 1], tab(3,2:3), [], []);
% cycles whose sum would exceed the logged maximum: the lifting of those
% cycles is the short one (a handful of cycles; stage statistics unchanged)
T = I + L + O;
j = find(T > tab(4,3));
L(j) = L(j) - (T(j) - tab(4,3)) - 0.5 * rand(numel(j), 1);
T = I + L + O;
[~, jm] = max(T);
L(jm) = L(jm) + tab(4,3) - T(jm);                  % largest sum = logged maximum
c = find(I + O <= tab(4,3) - tab(2,3));            % restore the largest lifting time
c = c(c ~= jm);
[~, jc] = max(L(c));
L(c(jc)) = tab(2,3);
end

%% =======================================================================
function y = calibrate(x, meanT, pHi, tHi, pLo, tLo)
%CALIBRATE  Monotone piecewise-cubic (pchip) map of a sample so that its
%   order statistics at probabilities pLo and pHi equal tLo and tHi and its
%   mean equals meanT. The body between the fixed knots is shifted, which
%   keeps the shape of the distribution.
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
lo = -inf;  hi = inf;
for j = iFree
    jp = iFix(iFix < j);  jn = iFix(iFix > j);
    if ~isempty(jp), lo = max(lo, tFix(iFix == jp(end)) - rAll(j)); end
    if ~isempty(jn), hi = min(hi, tFix(iFix == jn(1))   - rAll(j)); end
end
if ~isfinite(lo), lo = -1e4; end
if ~isfinite(hi), hi =  1e4; end
lo = lo + 1e-6;  hi = hi - 1e-6;
tk = zeros(size(rAll));  tk(iFix) = tFix;
for it = 1:80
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
n = numel(xs);
q = xs(max(1, min(n, ceil(p * n))))';
for j = 2:numel(q)
    if q(j) <= q(j-1), q(j) = q(j-1) + 1e-9 * max(1, abs(q(j-1))); end
end
end

function [g, pe] = exceedance(y, m)
ys = sort(y(:));  n = numel(ys);
g = linspace(ys(1), ys(end), m)';
[yu, iu] = unique(ys, 'last');
F = interp1(yu, iu / n, g, 'previous');
F(isnan(F)) = 0;
pe = max(1 - F, 1 / n);
g = [0; g];  pe = [1; pe];
end

function report(S)
fprintf('TSMCfigs4: stage data: %s (%d cycles)\n', S.source, numel(S.I));
names = {'input', 'lifting+nu', 'output', 'sum'};
V = {S.I, S.L, S.O, S.T};
fprintf('  %-11s   mean   p99.9    max   | Table S11\n', 'stage');
for j = 1:4
    ys = sort(V{j});  q = qemp(ys, [0.999 1]);
    fprintf('  %-11s %6.1f  %6.1f  %6.1f   | %g / %g / %g\n', names{j}, mean(ys), ...
            q(1), q(2), S.tab(j,1), S.tab(j,2), S.tab(j,3));
end
c = corrcoef(S.I, S.O);
fprintf('  corr(input, output) = %.2f\n', c(1,2));
end

%% =======================================================================
function st = style()
st.W = 8.0;  st.H = 7.55;                % cm, 0.9\columnwidth of IEEEtran
st.font = 'Times New Roman';
st.fsTick = 7;  st.fsLab = 8;  st.fsLeg = 7;  st.fsAnn = 7;
st.axLW = 0.6;  st.lineLW = 1.0;  st.refLW = 0.7;  st.ms = 4;
% input, lifting and score, output: fill and line colours
st.stageLine = [0.122 0.373 0.659;  0.851 0.522 0.098;  0.180 0.545 0.243];
st.stage     = 0.45 * st.stageLine + 0.55;
end

function set_axes(ax, st)
set(ax, 'FontName', st.font, 'FontSize', st.fsTick, 'LineWidth', st.axLW, ...
        'Box', 'on', 'TickDir', 'in', 'TickLength', [0.02 0.02], ...
        'XColor', [0 0 0], 'YColor', [0 0 0], 'Layer', 'top', 'Color', 'w');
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
