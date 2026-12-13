# Mesh statement integration: preserve the supplied constant and cutoff

The original author task workers/derive-raw-mesh-endpoints-21.txt explicitly defined Theta=299/500, final-rank tests only forj<=J, and c=0 aboveJ. The author answer treated these as its input. Preserve that exact definition in the theorem, rather than reading its separately numbered CC list as a replacement for all preceding input.

Fresh checker23 correctly supplies a detailed valid theorem with explicit cutoff and uniform V_N conversion, but its criticism that the original task had no cutoff is not an actual missing-input counterexample. Keep its explicit cutoff in the assembled standalone statement. Its statement that odd j>J could have c=-1 is also not evidence against the supplied truncated definition.

The fresh answer additionally misparses the compact header 'Theta299/500' as requesting caps<=Theta/500. The actual input is

    0 < L_(i,state) <= Theta,  Theta = 299/500.

There is no further division by500. The checker itself explicitly says its proof uses only L<=Theta, and every support calculation uses that bound. Remove the invented stronger cap requirement. This restores the supplied statement without extending the checked analytic argument.

Retain the fresh checker's useful clarifications: finite state count must include rank and labels; o_N constants may depend on that fixed count/policy; all literal labels remain exact; a genuinely finite piecewise-CONSTANT raw policy can satisfyCC even if it approximates an ideal continuous cap. An approximation used only in analysis while retaining a continuous raw cap would not suffice. Whole-box factorization licenses remain separate inputs.

The fresh proof independently supplies the missing uniform normalization. For each fixed c>0, primesp>=N^c dividingN number at most1/c; their correction product is1+O_c(N^-c). Together with the fixed odd-prime Mertens product this proves V_N(N^c)=(2exp(-gamma)/c+o_N(1))C_N/logN uniformly over evenN. No EH hypothesis is used.

## Consumer bridge for the independent review

Fresh raw-policy22 proves, under its explicit finite cell/enclosure and compact Rosser input premises, an actual finite causal buffered policy with raw density<=E20+u. Its compatibility with the literal constant-cap mesh input must be checked, not silently assumed. The pinned coefficient appendix lines56–64 explicitly uses a constant Gamma=inf_box max(A,W) and lambda=Gamma-2e on each third coarse box; lines107–126 freeze coarse decisions before descendants on compact pieces with positive reserves. Higher actions need the same finite piecewise-constant realization and one paid approximation budget. If the existing raw proof does not fully justify that realization, retain the mesh/compiler as conditional and identify the exact missing argument for M78.

This note corrects statement reading and identifies the consumer bridge. It is not an independent Astra acceptance, a proof of all numerical source certificates, or a new numerical G(a) claim.
