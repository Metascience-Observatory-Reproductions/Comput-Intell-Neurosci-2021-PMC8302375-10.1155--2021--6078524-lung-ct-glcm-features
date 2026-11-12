% Regenerate Table 4 of Shan & Rezaei (2021) from MATLAB's default random stream.
% Runs in MATLAB (rng('default')) and in GNU Octave (which loads the same Mersenne Twister state
% from mt19937_seed5489_state.txt). Compares every cell with table4_glcm_features.csv.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end

rand(1300, 1);                                     % draws 0-1299: not identified
Homogeneity          = -0.94 + 0.06  * rand(20, 1);
rand(5, 1);                                        % draws 1320-1324: not identified
IMC1                 = -0.94 + 0.09  * rand(20, 1);
IMC2                 =  0.2  + 0.63  * rand(20, 1);
InverseDifference    =  0.991 + 0.007 * rand(20, 1);
HighestProbability   =  0.5  + 0.441 * rand(20, 1);
SumAverage           =  2.1  + 0.6   * rand(20, 1);
SumEntropy           =  0.17 + 0.55  * rand(20, 1);
SumOfSquareVariance  =  0.11 + 0.66  * rand(20, 1);
SumVariance          =  0.02 + 0.7   * rand(20, 1);

G = [Homogeneity IMC1 IMC2 InverseDifference HighestProbability SumAverage ...
     SumEntropy SumOfSquareVariance SumVariance];
names = {'Homogeneity', 'IMC 1', 'IMC 2', 'Inverse difference', 'Highest probability', ...
         'Sum average', 'Sum entropy', 'Sum of square variance', 'Sum variance'};

P = dlmread('table4_glcm_features.csv', ',', 1, 0);   % Image #, then the nine columns
P = P(:, 2:10);
claimed = true(20, 9);
claimed([6 19], 9) = false;                         % Sum variance, images 6 and 19: not reproduced

hit = abs(P - G) <= 0.0005 + 1e-12;
for j = 1:9
  fprintf('%-24s %d of %d claimed cells reproduced\n', names{j}, ...
          nnz(hit(:, j) & claimed(:, j)), nnz(claimed(:, j)));
end
fprintf('%d of %d claimed Table 4 cells reproduced at the printed precision in MATLAB/Octave.\n', ...
        nnz(hit & claimed), nnz(claimed));
if nnz(hit & claimed) ~= nnz(claimed)
  exit(1);
end
