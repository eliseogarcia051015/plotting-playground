# %part1
# clear all;
# past = [82342, -1, 4519, 6723, 243040, -1, 1097, -1, 3368, -1];
# curr = [83717, 15000, 7696, 7200, 70000, 25, 4600, 2955, 9053, -1];
# names = {'NW Atlantic','NE Atlantic','SW Atlantic','Mediterranean','NW Indian',...
#          'NE Indian','SW Indian','SE Indian','N Pacific','S Pacific'};

# s = (curr - past) ./ past;
# a = (s + 1).^(1/135);

# %subpopulation calculations
# for i = 1:length(names)
#   if (past(i)==-1)
#     fprintf("%-15s has incomplete data\n", names{i});
#   else
#     fprintf('%-15s s = %.4f   a = %.6f\n', names{i}, s(i), a(i));
#   end
# end
# fprintf('\n');



# %part2
# A = [0, 0, 0, 0, 127, 4, 80;
#      0.6747, 0.7371, 0, 0, 0, 0, 0;
#      0, 0.0486, 0.6611, 0, 0, 0, 0;
#      0, 0, 0.0147, 0.6907, 0, 0, 0;
#      0, 0, 0, 0.0518, 0, 0, 0;
#      0, 0, 0, 0, 0.8091, 0, 0;
#      0, 0, 0, 0, 0, 0.8091, 0.8089;];
# [V1,D1] = eig(A);
# L1 = diag(D1);
# imax1 = find(L1 == max(L1));
# lambda = real(L1(imax1));
# fprintf('Dominant eigenvalue: %.6f\n', lambda);

# min_diff = abs(a(1) - lambda);
# best_i = 1;
# for i = 2:6
#     diff = abs(a(i) - lambda);
#     if diff < min_diff
#         min_diff = diff;
#         best_i = i;
#     end
# end
# fprintf('Subpopulation being modeled: %s (a = %.6f)\n\n', names{best_i}, a(best_i));

# % Part 3
# % sensitivity matrix S = (w1 * v1') / (w1' * v1) from page 131
# v1 = real(V1(:,imax1));   % right eigenvector (from eig(A))

# [V2,D2] = eig(A');
# L2 = diag(D2);
# imax2 = find(L2 == max(L2));
# w1 = real(V2(:,imax2));   % left eigenvector (from eig(A'))

# denom = w1' * v1;
# for i = 1:7
#     for j = 1:7
#         S(i,j) = (w1(i) * v1(j)) / denom;
#     end
# end

# fprintf('Sensitivity matrix:\n');
# for i = 1:7
#     for j = 1:7
#         fprintf('%8.4f ', S(i,j));
#     end
#     fprintf('\n');
# end