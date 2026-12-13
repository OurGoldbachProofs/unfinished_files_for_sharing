# Conditional band consumer: executed rational correction

The independent M78 check in workers/check-eh-band-consumer-20/parent-answer.md proves the counting implication from L and the displayed aggregate upper input U. It does not prove U. The edge cases, fixed band, prime-Mertens consumption and epsilon-before-N argument are retained. Its harmless bounds2N^(1-delta) and2sqrt(N) are both o(H_N); sharper unique ordering and omega(N) are unnecessary for the conclusion.

The displayed exact rational denominators in that answer contain transcription errors. The independently EXECUTED Fraction arithmetic in reproducibility/eh-band-margin-20.py and its matching JSON gives

    M = 5673724635575998142012272466081
        / 22428168935285040302566273539775500 > 0,

    c = M/2 = 5673724635575998142012272466081
              / 44856337870570080605132547079551000.

Replace the M78 answer's denominators22427116935285040302566273539775500 and44854233870570080605132547079551000 by these exact values. The numerator and input parameters remain unchanged. M is approximately0.00025297315407009576 and c approximately0.00012648657703504788.

With this corrected M, the checker's epsilon=M/100 still has cost<M/4 by u<1 and theta-beta>1/2. Alternatively the script's epsilon=M(theta-beta)/(4P), P=u-u²/2+u³/3, pays exactly M/4. After choosing epsilon, all remaining o(H_N) terms and the two elementary discarded counts can be made<=M H_N/4 simultaneously. Thus the EXACT conclusion from L and U is D1,1.3939(N)>=c H_N for every sufficiently large even N.

This is an arithmetic integration correction within batch90, preserving the original M78 artifact. The aggregate analytic input U is still under derivation and requires fresh independent checking and selective Astra review before this becomes an adopted conditional numerical milestone. No L-only or unconditional improvement is claimed.
