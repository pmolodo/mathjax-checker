# MathJax Macro Samples

## base

### `#`

Hash character. In a macro definition, stands for argument placeholders (#1, #2, etc.).

*Reserved LaTeX character.*

- **Literal:** `\def\sq#1{#1^2} \sq{x}`
- **Inline:** $\def\sq#1{#1^2} \sq{x}$
- **Block:**

  ```math
  \def\sq#1{#1^2} \sq{x}
  ```

### `%`

Comment character. Causes TeX to ignore the rest of the current line.

*Reserved LaTeX character.*

- **Literal:** `x^2 % example comment`
- **Inline:** $x^2 % example comment$
- **Block:**

  ```math
  x^2 % example comment
  ```

### `'`

Prime symbol. Produces a superscript prime when used in math mode.

- **Literal:** `f'(x)`
- **Inline:** $f'(x)$
- **Block:**

  ```math
  f'(x)
  ```

### `.`

Period or decimal point character in math mode.

- **Literal:** `3.14`
- **Inline:** $3.14$
- **Block:**

  ```math
  3.14
  ```

### `/`

Forward slash character used as a literal fraction separator in math mode.

- **Literal:** `a/b`
- **Inline:** $a/b$
- **Block:**

  ```math
  a/b
  ```

### `>`

Greater-than sign used as a relation symbol in math mode.

- **Literal:** `a > b`
- **Inline:** $a > b$
- **Block:**

  ```math
  a > b
  ```

### `\ `

Control space. Forces TeX to typeset a space character.

- **Literal:** `a\ b`
- **Inline:** $a\ b$
- **Block:**

  ```math
  a\ b
  ```

### `\!`

Negative thin space. Normally -3/18 em (-3mu). Synonym: \negthinspace.

- **Literal:** `I\!R`
- **Inline:** $I\!R$
- **Block:**

  ```math
  I\!R
  ```

### `\#`

Produces a literal hash/pound sign character.

- **Literal:** `\#1`
- **Inline:** $\#1$
- **Block:**

  ```math
  \#1
  ```

### `\$`

Produces a literal dollar sign character.

- **Literal:** `\$5`
- **Inline:** $\$5$
- **Block:**

  ```math
  \$5
  ```

### `\%`

Produces a literal percent sign character.

- **Literal:** `100\%`
- **Inline:** $100\%$
- **Block:**

  ```math
  100\%
  ```

### `\&`

Produces a literal ampersand character.

- **Literal:** `A\&B`
- **Inline:** $A\&B$
- **Block:**

  ```math
  A\&B
  ```

### `\*`

Asterisk operator, often used for multiplication or convolution.

- **Literal:** `f \* g`
- **Inline:** $f \* g$
- **Block:**

  ```math
  f \* g
  ```

### `\,`

Thin space. Normally 3/18 em (3mu). Synonym: \thinspace.

- **Literal:** `\int f(x)\,dx`
- **Inline:** $\int f(x)\,dx$
- **Block:**

  ```math
  \int f(x)\,dx
  ```

### `\;`

Thick space. Normally 5/18 em (5mu plus 5mu). Synonym: \thickspace.

- **Literal:** `a\;b`
- **Inline:** $a\;b$
- **Block:**

  ```math
  a\;b
  ```

### `\>`

Medium space. Normally 4/18 em (4mu plus 2mu minus 4mu). Synonym: \medspace.

- **Literal:** `a\>b`
- **Inline:** $a\>b$
- **Block:**

  ```math
  a\>b
  ```

### `\AA`

Angstrom unit symbol - uppercase letter A with a ring above (A with ring).

- **Literal:** `\AA`
- **Inline:** $\AA$
- **Block:**

  ```math
  \AA
  ```

### `\And`

Produces a literal ampersand (&) symbol in math mode.

- **Literal:** `A \And B`
- **Inline:** $A \And B$
- **Block:**

  ```math
  A \And B
  ```

### `\Arrowvert`

Double vertical bar segment used internally for stretchy delimiters. Not intended for direct use.

- **Literal:** `\left\| x \middle\Arrowvert y \right\|`
- **Inline:** $\left\| x \middle\Arrowvert y \right\|$
- **Block:**

  ```math
  \left\| x \middle\Arrowvert y \right\|
  ```

### `\Bbb`

Renders the argument in blackboard bold (double-struck) font.

- **Literal:** `\Bbb{R}`
- **Inline:** $\Bbb{R}$
- **Block:**

  ```math
  \Bbb{R}
  ```

### `\Big`

Scales the following delimiter to the second enlarged size (larger than \big).

- **Literal:** `\Big( \frac{a}{b} \Big)`
- **Inline:** $\Big( \frac{a}{b} \Big)$
- **Block:**

  ```math
  \Big( \frac{a}{b} \Big)
  ```

### `\Bigg`

Scales the following delimiter to the fourth (largest standard) enlarged size.

- **Literal:** `\Bigg( \frac{a}{b} \Bigg)`
- **Inline:** $\Bigg( \frac{a}{b} \Bigg)$
- **Block:**

  ```math
  \Bigg( \frac{a}{b} \Bigg)
  ```

### `\Biggl`

Scales the following left delimiter to the fourth (largest) enlarged size, treating it as an opening (OPEN class) delimiter.

- **Literal:** `\Biggl( \frac{a}{b} \Biggr)`
- **Inline:** $\Biggl( \frac{a}{b} \Biggr)$
- **Block:**

  ```math
  \Biggl( \frac{a}{b} \Biggr)
  ```

### `\Biggm`

Scales the following delimiter to the fourth (largest) enlarged size, treating it as a middle (REL class) delimiter.

- **Literal:** `x \Biggm| y`
- **Inline:** $x \Biggm| y$
- **Block:**

  ```math
  x \Biggm| y
  ```

### `\Biggr`

Scales the following right delimiter to the fourth (largest) enlarged size, treating it as a closing (CLOSE class) delimiter.

- **Literal:** `\Biggl( \frac{a}{b} \Biggr)`
- **Inline:** $\Biggl( \frac{a}{b} \Biggr)$
- **Block:**

  ```math
  \Biggl( \frac{a}{b} \Biggr)
  ```

### `\Bigl`

Scales the following left delimiter to the second enlarged size, treating it as an opening (OPEN class) delimiter.

- **Literal:** `\Bigl( \frac{a}{b} \Bigr)`
- **Inline:** $\Bigl( \frac{a}{b} \Bigr)$
- **Block:**

  ```math
  \Bigl( \frac{a}{b} \Bigr)
  ```

### `\Bigm`

Scales the following delimiter to the second enlarged size, treating it as a middle (REL class) delimiter.

- **Literal:** `x \Bigm| y`
- **Inline:** $x \Bigm| y$
- **Block:**

  ```math
  x \Bigm| y
  ```

### `\Bigr`

Scales the following right delimiter to the second enlarged size, treating it as a closing (CLOSE class) delimiter.

- **Literal:** `\Bigl( \frac{a}{b} \Bigr)`
- **Inline:** $\Bigl( \frac{a}{b} \Bigr)$
- **Block:**

  ```math
  \Bigl( \frac{a}{b} \Bigr)
  ```

### `\Delta`

Uppercase Greek letter Delta (Δ), often used for increments or differences.

- **Literal:** `\Delta x`
- **Inline:** $\Delta x$
- **Block:**

  ```math
  \Delta x
  ```

### `\Downarrow`

Double-line downward arrow symbol (⇓), used as a relation or delimiter.

- **Literal:** `\Downarrow`
- **Inline:** $\Downarrow$
- **Block:**

  ```math
  \Downarrow
  ```

### `\Gamma`

Uppercase Greek letter Gamma (\u0393).

- **Literal:** `\Gamma(n+1) = n!`
- **Inline:** $\Gamma(n+1) = n!$
- **Block:**

  ```math
  \Gamma(n+1) = n!
  ```

### `\Huge`

Switches to the largest standard font size (same as \huge in most document classes).

- **Literal:** `{\Huge Large text}`
- **Inline:** ${\Huge Large text}$
- **Block:**

  ```math
  {\Huge Large text}
  ```

### `\LARGE`

Switches to an even larger font size (17.28pt in a 10pt document). Declaration form; not valid in math mode.

- **Literal:** `{\LARGE LARGE text}`
- **Inline:** ${\LARGE LARGE text}$
- **Block:**

  ```math
  {\LARGE LARGE text}
  ```

### `\LaTeX`

Produces the LaTeX logo with correct typographic spacing.

- **Literal:** `\LaTeX`
- **Inline:** $\LaTeX$
- **Block:**

  ```math
  \LaTeX
  ```

### `\Lambda`

Produces the uppercase Greek letter Lambda (Λ).

- **Literal:** `\Lambda`
- **Inline:** $\Lambda$
- **Block:**

  ```math
  \Lambda
  ```

### `\Large`

Switches to a larger font size (14.4pt in a 10pt document). Declaration form; not valid in math mode.

- **Literal:** `{\Large Large text}`
- **Inline:** ${\Large Large text}$
- **Block:**

  ```math
  {\Large Large text}
  ```

### `\Leftarrow`

Produces a double-line left arrow (⇐).

- **Literal:** `A \Leftarrow B`
- **Inline:** $A \Leftarrow B$
- **Block:**

  ```math
  A \Leftarrow B
  ```

### `\Leftrightarrow`

Produces a double-line bidirectional arrow (⇔). Often used for logical equivalence.

- **Literal:** `A \Leftrightarrow B`
- **Inline:** $A \Leftrightarrow B$
- **Block:**

  ```math
  A \Leftrightarrow B
  ```

### `\Longleftarrow`

Produces a long double left arrow (⟸).

- **Literal:** `A \Longleftarrow B`
- **Inline:** $A \Longleftarrow B$
- **Block:**

  ```math
  A \Longleftarrow B
  ```

### `\Longleftrightarrow`

Produces a long double bidirectional arrow (⟺). Often used for logical equivalence in proofs.

- **Literal:** `A \Longleftrightarrow B`
- **Inline:** $A \Longleftrightarrow B$
- **Block:**

  ```math
  A \Longleftrightarrow B
  ```

### `\Longrightarrow`

Produces a long double-line right arrow (=>), used for logical implication over a long distance.

- **Literal:** `P \Longrightarrow Q`
- **Inline:** $P \Longrightarrow Q$
- **Block:**

  ```math
  P \Longrightarrow Q
  ```

### `\Omega`

Produces the uppercase Greek letter Omega (U+03A9, Ω).

- **Literal:** `R = 100\,\Omega`
- **Inline:** $R = 100\,\Omega$
- **Block:**

  ```math
  R = 100\,\Omega
  ```

### `\Phi`

Produces the uppercase Greek letter Phi (\u03a6).

- **Literal:** `\Phi(x)`
- **Inline:** $\Phi(x)$
- **Block:**

  ```math
  \Phi(x)
  ```

### `\Pi`

Produces the uppercase Greek letter Pi (\u03a0), also used as the product operator symbol.

- **Literal:** `\Pi_{i=1}^{n} a_i`
- **Inline:** $\Pi_{i=1}^{n} a_i$
- **Block:**

  ```math
  \Pi_{i=1}^{n} a_i
  ```

### `\Psi`

Produces the uppercase Greek letter Psi (\u03a8).

- **Literal:** `\Psi = \psi_1 + \psi_2`
- **Inline:** $\Psi = \psi_1 + \psi_2$
- **Block:**

  ```math
  \Psi = \psi_1 + \psi_2
  ```

### `\Rightarrow`

Produces a right-pointing double-line (implies) arrow (\u21d2).

- **Literal:** `P \Rightarrow Q`
- **Inline:** $P \Rightarrow Q$
- **Block:**

  ```math
  P \Rightarrow Q
  ```

### `\Rule`

MathJax-specific variant of \rule that takes three required dimension arguments (width, height, depth) and fills the rectangle with the current color.

- **Literal:** `\Rule{2em}{1em}{0.5em}`
- **Inline:** $\Rule{2em}{1em}{0.5em}$
- **Block:**

  ```math
  \Rule{2em}{1em}{0.5em}
  ```

### `\S`

Produces the section sign (§), used to reference sections in legal, academic, or formal documents.

- **Literal:** `\text{\S}2.3`
- **Inline:** $\text{\S}2.3$
- **Block:**

  ```math
  \text{\S}2.3
  ```

### `\Sigma`

Produces the uppercase Greek letter Sigma (Unicode Σ). Used in mathematics to denote summation or as a general uppercase Greek letter.

- **Literal:** `\Sigma_{i=1}^{n} i`
- **Inline:** $\Sigma_{i=1}^{n} i$
- **Block:**

  ```math
  \Sigma_{i=1}^{n} i
  ```

### `\Space`

MathJax-specific command that produces a large blank space by creating a filled box with specified dimensions (a 'blank' rule). Similar to \Rule but renders as invisible space.

- **Literal:** `a\Space{2em}{1em}{0pt}b`
- **Inline:** $a\Space{2em}{1em}{0pt}b$
- **Block:**

  ```math
  a\Space{2em}{1em}{0pt}b
  ```

### `\TeX`

Renders the TeX logo (TE​X with characteristic kerning).

- **Literal:** `\TeX`
- **Inline:** $\TeX$
- **Block:**

  ```math
  \TeX
  ```

### `\Theta`

Produces the uppercase Greek letter Theta (Θ).

- **Literal:** `\Theta`
- **Inline:** $\Theta$
- **Block:**

  ```math
  \Theta
  ```

### `\Tiny`

A non-standard variant of \tiny that sets an even smaller font size.

- **Literal:** `\Tiny AB`
- **Inline:** $\Tiny AB$
- **Block:**

  ```math
  \Tiny AB
  ```

### `\Uparrow`

Produces a double-line upward-pointing arrow symbol (⇑).

- **Literal:** `\Uparrow`
- **Inline:** $\Uparrow$
- **Block:**

  ```math
  \Uparrow
  ```

### `\Updownarrow`

Produces a double-line bidirectional vertical arrow (⇕).

- **Literal:** `\Updownarrow`
- **Inline:** $\Updownarrow$
- **Block:**

  ```math
  \Updownarrow
  ```

### `\Upsilon`

Produces the uppercase Greek letter Upsilon (Υ).

- **Literal:** `\Upsilon`
- **Inline:** $\Upsilon$
- **Block:**

  ```math
  \Upsilon
  ```

### `\Vert`

Produces a double vertical bar (∥) used as a delimiter, typically for norms.

- **Literal:** `\Vert x \Vert`
- **Inline:** $\Vert x \Vert$
- **Block:**

  ```math
  \Vert x \Vert
  ```

### `\Xi`

Produces the uppercase Greek letter Xi (Ξ).

- **Literal:** `\Xi`
- **Inline:** $\Xi$
- **Block:**

  ```math
  \Xi
  ```

### `\\`

Line break command. Ends the current line and begins a new one. Accepts optional extra vertical space argument.

- **Literal:** `a \\ b`
- **Inline:** $a \\ b$
- **Block:**

  ```math
  a \\ b
  ```

### `\_`

Produces a literal underscore character.

- **Literal:** `a\_2`
- **Inline:** $a\_2$
- **Block:**

  ```math
  a\_2
  ```

### `\above`

TeX primitive for creating fractions with a specified bar thickness. Syntax: {numerator \above dimen denominator}.

- **Literal:** `{a+1 \above 1pt b}`
- **Inline:** ${a+1 \above 1pt b}$
- **Block:**

  ```math
  {a+1 \above 1pt b}
  ```

### `\abovewithdelims`

TeX primitive for creating fractions with custom surrounding delimiters and specified bar thickness. Syntax: {numerator \abovewithdelims delim1 delim2 dimen denominator}.

- **Literal:** `{a+1 \abovewithdelims [ ] 1pt b}`
- **Inline:** ${a+1 \abovewithdelims [ ] 1pt b}$
- **Block:**

  ```math
  {a+1 \abovewithdelims [ ] 1pt b}
  ```

### `\acute`

Applies an acute accent mark above the argument in math mode.

- **Literal:** `\acute{a}`
- **Inline:** $\acute{a}$
- **Block:**

  ```math
  \acute{a}
  ```

### `\aleph`

Hebrew letter aleph (\u2135). Commonly used for transfinite cardinal numbers.

- **Literal:** `\aleph_0`
- **Inline:** $\aleph_0$
- **Block:**

  ```math
  \aleph_0
  ```

### `\allowbreak`

Inserts a breakpoint to allow line breaking at a position where TeX would not normally break.

- **Literal:** `a + b\allowbreak + c`
- **Inline:** $a + b\allowbreak + c$
- **Block:**

  ```math
  a + b\allowbreak + c
  ```

### `\alpha`

Lowercase Greek letter alpha (\u03B1).

- **Literal:** `\alpha + \beta`
- **Inline:** $\alpha + \beta$
- **Block:**

  ```math
  \alpha + \beta
  ```

### `\amalg`

Amalgamation (coproduct) operator symbol (\u2A3F). Often used for co-products in category theory.

- **Literal:** `A \amalg B`
- **Inline:** $A \amalg B$
- **Block:**

  ```math
  A \amalg B
  ```

### `\angle`

Geometric angle symbol (\u2220).

- **Literal:** `\angle ABC`
- **Inline:** $\angle ABC$
- **Block:**

  ```math
  \angle ABC
  ```

### `\approx`

Almost equal to / approximately equal relation symbol (\u2248).

- **Literal:** `a \approx b`
- **Inline:** $a \approx b$
- **Block:**

  ```math
  a \approx b
  ```

### `\arg`

Complex argument function. Renders as upright 'arg' with proper math operator spacing.

- **Literal:** `\arg(z)`
- **Inline:** $\arg(z)$
- **Block:**

  ```math
  \arg(z)
  ```

### `\array`

Array environment for typesetting aligned columns of math expressions. Synonym for the {array} environment.

- **Literal:** `\begin{array}{cc} a & b \\ c & d \end{array}`
- **Inline:** $\begin{array}{cc} a & b \\ c & d \end{array}$
- **Block:**

  ```math
  \begin{array}{cc} a & b \\ c & d \end{array}
  ```

### `\arrowvert`

Single vertical bar segment used internally for stretchy delimiters. Not intended for direct use.

- **Literal:** `\left\{ x \middle\arrowvert x > 0 \right\}`
- **Inline:** $\left\{ x \middle\arrowvert x > 0 \right\}$
- **Block:**

  ```math
  \left\{ x \middle\arrowvert x > 0 \right\}
  ```

### `\ast`

Asterisk operator used for binary operations such as convolution (\u2217). Six-pointed star shape.

- **Literal:** `f \ast g`
- **Inline:** $f \ast g$
- **Block:**

  ```math
  f \ast g
  ```

### `\asymp`

Asymptotically equivalent relation symbol (\u224D).

- **Literal:** `f(n) \asymp g(n)`
- **Inline:** $f(n) \asymp g(n)$
- **Block:**

  ```math
  f(n) \asymp g(n)
  ```

### `\atop`

TeX primitive for stacking two expressions vertically without a fraction bar. Syntax: {numerator \atop denominator}.

- **Literal:** `{a \atop b}`
- **Inline:** ${a \atop b}$
- **Block:**

  ```math
  {a \atop b}
  ```

### `\atopwithdelims`

TeX primitive for stacking two expressions vertically with surrounding delimiters but no fraction bar.

- **Literal:** `{n \atopwithdelims ( ) k}`
- **Inline:** ${n \atopwithdelims ( ) k}$
- **Block:**

  ```math
  {n \atopwithdelims ( ) k}
  ```

### `\backslash`

Backslash character as a math symbol.

- **Literal:** `a \backslash b`
- **Inline:** $a \backslash b$
- **Block:**

  ```math
  a \backslash b
  ```

### `\badbreak`

Marks a position as a discouraged (bad) line break point in math mode.

- **Literal:** `a + b \badbreak + c`
- **Inline:** $a + b \badbreak + c$
- **Block:**

  ```math
  a + b \badbreak + c
  ```

### `\bar`

Places a bar (overline) accent over the argument.

- **Literal:** `\bar{x}`
- **Inline:** $\bar{x}$
- **Block:**

  ```math
  \bar{x}
  ```

### `\begin`

Begins a named math environment (paired with \end{name}).

- **Literal:** `\begin{matrix} a & b \\ c & d \end{matrix}`
- **Inline:** $\begin{matrix} a & b \\ c & d \end{matrix}$
- **Block:**

  ```math
  \begin{matrix} a & b \\ c & d \end{matrix}
  ```

### `\beta`

Produces the lowercase Greek letter beta (beta).

- **Literal:** `\alpha + \beta`
- **Inline:** $\alpha + \beta$
- **Block:**

  ```math
  \alpha + \beta
  ```

### `\bf`

Switches to bold font for letters and digits within the current group.

- **Literal:** `{\bf ab}cd`
- **Inline:** ${\bf ab}cd$
- **Block:**

  ```math
  {\bf ab}cd
  ```

### `\big`

Scales the following delimiter to the first (smallest) enlarged size.

- **Literal:** `\big( \frac{a}{b} \big)`
- **Inline:** $\big( \frac{a}{b} \big)$
- **Block:**

  ```math
  \big( \frac{a}{b} \big)
  ```

### `\bigcap`

Large intersection operator (big cap), taking limits above and below.

- **Literal:** `\bigcap_{i=1}^{n} A_i`
- **Inline:** $\bigcap_{i=1}^{n} A_i$
- **Block:**

  ```math
  \bigcap_{i=1}^{n} A_i
  ```

### `\bigcirc`

Large circle binary operator symbol.

- **Literal:** `f \bigcirc g`
- **Inline:** $f \bigcirc g$
- **Block:**

  ```math
  f \bigcirc g
  ```

### `\bigcup`

Large union operator (big cup), taking limits above and below.

- **Literal:** `\bigcup_{i=1}^{n} A_i`
- **Inline:** $\bigcup_{i=1}^{n} A_i$
- **Block:**

  ```math
  \bigcup_{i=1}^{n} A_i
  ```

### `\bigg`

Scales the following delimiter to the third enlarged size.

- **Literal:** `\bigg( \frac{a}{b} \bigg)`
- **Inline:** $\bigg( \frac{a}{b} \bigg)$
- **Block:**

  ```math
  \bigg( \frac{a}{b} \bigg)
  ```

### `\biggl`

Scales the following left delimiter to the third enlarged size, treating it as an opening (OPEN class) delimiter.

- **Literal:** `\biggl( \frac{a}{b} \biggr)`
- **Inline:** $\biggl( \frac{a}{b} \biggr)$
- **Block:**

  ```math
  \biggl( \frac{a}{b} \biggr)
  ```

### `\biggm`

Scales the following delimiter to the third enlarged size, treating it as a middle (REL class) delimiter.

- **Literal:** `x \biggm| y`
- **Inline:** $x \biggm| y$
- **Block:**

  ```math
  x \biggm| y
  ```

### `\biggr`

Scales the following right delimiter to the third enlarged size, treating it as a closing (CLOSE class) delimiter.

- **Literal:** `\biggl( \frac{a}{b} \biggr)`
- **Inline:** $\biggl( \frac{a}{b} \biggr)$
- **Block:**

  ```math
  \biggl( \frac{a}{b} \biggr)
  ```

### `\bigl`

Scales the following left delimiter to the first (smallest) enlarged size, treating it as an opening (OPEN class) delimiter.

- **Literal:** `\bigl( \frac{a}{b} \bigr)`
- **Inline:** $\bigl( \frac{a}{b} \bigr)$
- **Block:**

  ```math
  \bigl( \frac{a}{b} \bigr)
  ```

### `\bigm`

Scales the following delimiter to the first (smallest) enlarged size, treating it as a middle (REL class) delimiter.

- **Literal:** `x \bigm| y`
- **Inline:** $x \bigm| y$
- **Block:**

  ```math
  x \bigm| y
  ```

### `\bigodot`

Large circled dot operator, taking limits above and below.

- **Literal:** `\bigodot_{i=1}^{n} v_i`
- **Inline:** $\bigodot_{i=1}^{n} v_i$
- **Block:**

  ```math
  \bigodot_{i=1}^{n} v_i
  ```

### `\bigoplus`

Large circled plus (direct sum) operator, taking limits above and below.

- **Literal:** `\bigoplus_{i=1}^{n} V_i`
- **Inline:** $\bigoplus_{i=1}^{n} V_i$
- **Block:**

  ```math
  \bigoplus_{i=1}^{n} V_i
  ```

### `\bigotimes`

Large circled times (tensor product) operator, taking limits above and below.

- **Literal:** `\bigotimes_{i=1}^{n} V_i`
- **Inline:** $\bigotimes_{i=1}^{n} V_i$
- **Block:**

  ```math
  \bigotimes_{i=1}^{n} V_i
  ```

### `\bigr`

Scales the following right delimiter to the first (smallest) enlarged size, treating it as a closing (CLOSE class) delimiter.

- **Literal:** `\bigl( \frac{a}{b} \bigr)`
- **Inline:** $\bigl( \frac{a}{b} \bigr)$
- **Block:**

  ```math
  \bigl( \frac{a}{b} \bigr)
  ```

### `\bigsqcup`

Large square cup (disjoint union) operator, taking limits above and below.

- **Literal:** `\bigsqcup_{i=1}^{n} A_i`
- **Inline:** $\bigsqcup_{i=1}^{n} A_i$
- **Block:**

  ```math
  \bigsqcup_{i=1}^{n} A_i
  ```

### `\bigtriangledown`

Large downward-pointing triangle, used as a binary operator.

- **Literal:** `A \bigtriangledown B`
- **Inline:** $A \bigtriangledown B$
- **Block:**

  ```math
  A \bigtriangledown B
  ```

### `\bigtriangleup`

Large upward-pointing triangle, used as a binary operator.

- **Literal:** `A \bigtriangleup B`
- **Inline:** $A \bigtriangleup B$
- **Block:**

  ```math
  A \bigtriangleup B
  ```

### `\biguplus`

Large disjoint union (uplus) operator, taking limits above and below.

- **Literal:** `\biguplus_{i=1}^{n} S_i`
- **Inline:** $\biguplus_{i=1}^{n} S_i$
- **Block:**

  ```math
  \biguplus_{i=1}^{n} S_i
  ```

### `\bigvee`

Large logical OR (disjunction) operator, taking limits above and below.

- **Literal:** `\bigvee_{i=1}^{n} P_i`
- **Inline:** $\bigvee_{i=1}^{n} P_i$
- **Block:**

  ```math
  \bigvee_{i=1}^{n} P_i
  ```

### `\bigwedge`

Large logical AND (conjunction) operator, taking limits above and below.

- **Literal:** `\bigwedge_{i=1}^{n} Q_i`
- **Inline:** $\bigwedge_{i=1}^{n} Q_i$
- **Block:**

  ```math
  \bigwedge_{i=1}^{n} Q_i
  ```

### `\bmod`

Modulo operator in binary (infix) form with proper surrounding spacing.

- **Literal:** `5 \bmod 3`
- **Inline:** $5 \bmod 3$
- **Block:**

  ```math
  5 \bmod 3
  ```

### `\bot`

Bottom element symbol, used in logic for falsehood or in geometry for perpendicularity.

- **Literal:** `p \land \lnot p \Rightarrow \bot`
- **Inline:** $p \land \lnot p \Rightarrow \bot$
- **Block:**

  ```math
  p \land \lnot p \Rightarrow \bot
  ```

### `\bowtie`

Bowtie relation symbol.

- **Literal:** `A \bowtie B`
- **Inline:** $A \bowtie B$
- **Block:**

  ```math
  A \bowtie B
  ```

### `\brace`

Produces brace notation for Stirling numbers of the second kind, placed between two sub-expressions.

- **Literal:** `{n \brace k}`
- **Inline:** ${n \brace k}$
- **Block:**

  ```math
  {n \brace k}
  ```

### `\bracevert`

Internal delimiter used to create stretchy brace vertical segments.

- **Literal:** `\left\lbrace f \middle\bracevert x > 0 \right\rbrace`
- **Inline:** $\left\lbrace f \middle\bracevert x > 0 \right\rbrace$
- **Block:**

  ```math
  \left\lbrace f \middle\bracevert x > 0 \right\rbrace
  ```

### `\brack`

Produces bracket notation for Stirling numbers of the first kind, placed between two sub-expressions.

- **Literal:** `{n \brack k}`
- **Inline:** ${n \brack k}$
- **Block:**

  ```math
  {n \brack k}
  ```

### `\break`

Forces a line break; a TeX primitive equivalent to double-backslash in certain contexts.

- **Literal:** `a + b \break + c`
- **Inline:** $a + b \break + c$
- **Block:**

  ```math
  a + b \break + c
  ```

### `\breakAlign`

Sets vertical alignment for cells, rows, or columns in alignment environments that contain line breaks.

- **Literal:** `\begin{align}\breakAlign{t}{bt} x &= y \\ a &= b\end{align}`
- **Inline:** $\begin{align}\breakAlign{t}{bt} x &= y \\ a &= b\end{align}$
- **Block:**

  ```math
  \begin{align}\breakAlign{t}{bt} x &= y \\ a &= b\end{align}
  ```

### `\breve`

Places a breve (short arc) accent over the argument.

- **Literal:** `\breve{a}`
- **Inline:** $\breve{a}$
- **Block:**

  ```math
  \breve{a}
  ```

### `\buildrel`

Builds a custom relation by placing one expression above another symbol, e.g. text above an arrow.

- **Literal:** `\buildrel \alpha \over \longrightarrow`
- **Inline:** $\buildrel \alpha \over \longrightarrow$
- **Block:**

  ```math
  \buildrel \alpha \over \longrightarrow
  ```

### `\bullet`

Bullet point binary operator symbol.

- **Literal:** `a \bullet b`
- **Inline:** $a \bullet b$
- **Block:**

  ```math
  a \bullet b
  ```

### `\cal`

Switches to calligraphic font style for uppercase letters within the current group.

- **Literal:** `{\cal A}`
- **Inline:** ${\cal A}$
- **Block:**

  ```math
  {\cal A}
  ```

### `\cap`

Set intersection (cap) binary operator.

- **Literal:** `A \cap B`
- **Inline:** $A \cap B$
- **Block:**

  ```math
  A \cap B
  ```

### `\cases`

Creates a piecewise-defined function structure with a left curly brace, aligning expressions and conditions using & and \cr.

- **Literal:** `f(x) = \cases{x & \text{if } x \ge 0 \cr -x & \text{if } x < 0}`
- **Inline:** $f(x) = \cases{x & \text{if } x \ge 0 \cr -x & \text{if } x < 0}$
- **Block:**

  ```math
  f(x) = \cases{x & \text{if } x \ge 0 \cr -x & \text{if } x < 0}
  ```

### `\cdot`

Centered dot used as a binary multiplication operator.

- **Literal:** `a \cdot b`
- **Inline:** $a \cdot b$
- **Block:**

  ```math
  a \cdot b
  ```

### `\cdotp`

Centered dot treated as punctuation rather than a binary operator, resulting in different spacing from \cdot.

- **Literal:** `\rm s \cdotp h`
- **Inline:** $\rm s \cdotp h$
- **Block:**

  ```math
  \rm s \cdotp h
  ```

### `\cdots`

Horizontal ellipsis with dots raised to the center of the line, typically used between binary operators.

- **Literal:** `a_1 + a_2 + \cdots + a_n`
- **Inline:** $a_1 + a_2 + \cdots + a_n$
- **Block:**

  ```math
  a_1 + a_2 + \cdots + a_n
  ```

### `\char`

Generates a character from its Unicode code point using standard TeX syntax. The code point can be given in decimal, hexadecimal (prefixed with "), octal (prefixed with '), or via backtick notation.

- **Literal:** `\char"41`
- **Inline:** $\char"41$
- **Block:**

  ```math
  \char"41
  ```

### `\check`

Places a check (hacek/caron) accent above a character in math mode.

- **Literal:** `\check{a}`
- **Inline:** $\check{a}$
- **Block:**

  ```math
  \check{a}
  ```

### `\chi`

Lowercase Greek letter chi.

- **Literal:** `\chi`
- **Inline:** $\chi$
- **Block:**

  ```math
  \chi
  ```

### `\choose`

Produces binomial coefficient notation; legacy alternative to \binom. The expression {n \choose k} renders as 'n choose k' in parentheses.

- **Literal:** `{n \choose k}`
- **Inline:** ${n \choose k}$
- **Block:**

  ```math
  {n \choose k}
  ```

### `\circ`

Circle/ring binary operator, used for function composition.

- **Literal:** `f \circ g`
- **Inline:** $f \circ g$
- **Block:**

  ```math
  f \circ g
  ```

### `\clubsuit`

Club card suit symbol (♣).

- **Literal:** `\clubsuit`
- **Inline:** $\clubsuit$
- **Block:**

  ```math
  \clubsuit
  ```

### `\colon`

Colon treated as punctuation rather than a relation, giving different spacing than a bare colon in math mode.

- **Literal:** `f \colon A \to B`
- **Inline:** $f \colon A \to B$
- **Block:**

  ```math
  f \colon A \to B
  ```

### `\cong`

Congruent to relation symbol (≅).

- **Literal:** `A \cong B`
- **Inline:** $A \cong B$
- **Block:**

  ```math
  A \cong B
  ```

### `\coprod`

Coproduct large operator (∐), the dual of the product operator.

- **Literal:** `\coprod_{i=1}^{n} A_i`
- **Inline:** $\coprod_{i=1}^{n} A_i$
- **Block:**

  ```math
  \coprod_{i=1}^{n} A_i
  ```

### `\cr`

Carriage return / line separator in alignment environments such as \eqalign, \cases, and matrices.

- **Literal:** `\matrix{a & b \cr c & d}`
- **Inline:** $\matrix{a & b \cr c & d}$
- **Block:**

  ```math
  \matrix{a & b \cr c & d}
  ```

### `\cup`

Set union binary operator (∪).

- **Literal:** `A \cup B`
- **Inline:** $A \cup B$
- **Block:**

  ```math
  A \cup B
  ```

### `\dagger`

Dagger symbol (†), used as a binary operator or footnote marker.

- **Literal:** `A^\dagger`
- **Inline:** $A^\dagger$
- **Block:**

  ```math
  A^\dagger
  ```

### `\dashv`

Reversed turnstile relation symbol (⊣): a vertical bar with a dash on the left.

- **Literal:** `A \dashv B`
- **Inline:** $A \dashv B$
- **Block:**

  ```math
  A \dashv B
  ```

### `\ddagger`

Double dagger symbol (‡), used as a binary operator or footnote marker.

- **Literal:** `A^\ddagger`
- **Inline:** $A^\ddagger$
- **Block:**

  ```math
  A^\ddagger
  ```

### `\ddot`

Double dot (dieresis/umlaut) accent above a character in math mode, often used for second time derivatives.

- **Literal:** `\ddot{x}`
- **Inline:** $\ddot{x}$
- **Block:**

  ```math
  \ddot{x}
  ```

### `\ddots`

Diagonal ellipsis (⋱), typically used in matrices to indicate omitted diagonal elements.

- **Literal:** `\begin{pmatrix} a & \cdots & 0 \\ \vdots & \ddots & \vdots \\ 0 & \cdots & z \end{pmatrix}`
- **Inline:** $\begin{pmatrix} a & \cdots & 0 \\ \vdots & \ddots & \vdots \\ 0 & \cdots & z \end{pmatrix}$
- **Block:**

  ```math
  \begin{pmatrix} a & \cdots & 0 \\ \vdots & \ddots & \vdots \\ 0 & \cdots & z \end{pmatrix}
  ```

### `\deg`

Degree math operator, renders as 'deg' in roman font.

- **Literal:** `\deg(f)`
- **Inline:** $\deg(f)$
- **Block:**

  ```math
  \deg(f)
  ```

### `\delta`

Lowercase Greek letter delta (δ).

- **Literal:** `\delta`
- **Inline:** $\delta$
- **Block:**

  ```math
  \delta
  ```

### `\diamond`

Diamond binary operator (⋄).

- **Literal:** `a \diamond b`
- **Inline:** $a \diamond b$
- **Block:**

  ```math
  a \diamond b
  ```

### `\diamondsuit`

Diamond card suit symbol (♢).

- **Literal:** `\diamondsuit`
- **Inline:** $\diamondsuit$
- **Block:**

  ```math
  \diamondsuit
  ```

### `\dim`

Dimension math operator, renders as 'dim' in roman font.

- **Literal:** `\dim(V)`
- **Inline:** $\dim(V)$
- **Block:**

  ```math
  \dim(V)
  ```

### `\displaylines`

Displays multiple centered math lines without alignment between them; each line is independently centered.

- **Literal:** `\displaylines{a = a \cr b = b}`
- **Inline:** $\displaylines{a = a \cr b = b}$
- **Block:**

  ```math
  \displaylines{a = a \cr b = b}
  ```

### `\displaystyle`

Forces display-style math formatting within inline math or nested contexts, enlarging operators and positioning limits above/below.

- **Literal:** `{\displaystyle \sum_{i=1}^{n} a_i}`
- **Inline:** ${\displaystyle \sum_{i=1}^{n} a_i}$
- **Block:**

  ```math
  {\displaystyle \sum_{i=1}^{n} a_i}
  ```

### `\dot`

Single dot accent above a character in math mode, often used for first time derivatives.

- **Literal:** `\dot{x}`
- **Inline:** $\dot{x}$
- **Block:**

  ```math
  \dot{x}
  ```

### `\doteq`

Dot-over-equals relation symbol (≐), meaning 'approaches the limit' or 'defined as'.

- **Literal:** `a \doteq b`
- **Inline:** $a \doteq b$
- **Block:**

  ```math
  a \doteq b
  ```

### `\dots`

Generic ellipsis that automatically adapts placement based on context (baseline or centered). Part of amsmath.

- **Literal:** `a_1, a_2, \dots, a_n`
- **Inline:** $a_1, a_2, \dots, a_n$
- **Block:**

  ```math
  a_1, a_2, \dots, a_n
  ```

### `\dotsb`

Ellipsis appropriate for use between binary operators or relations.

- **Literal:** `x_1 + x_2 + \dotsb + x_n`
- **Inline:** $x_1 + x_2 + \dotsb + x_n$
- **Block:**

  ```math
  x_1 + x_2 + \dotsb + x_n
  ```

### `\dotsc`

Ellipsis appropriate for use after commas.

- **Literal:** `x_1, x_2, \dotsc, x_n`
- **Inline:** $x_1, x_2, \dotsc, x_n$
- **Block:**

  ```math
  x_1, x_2, \dotsc, x_n
  ```

### `\dotsi`

Ellipsis appropriate for use with integrals.

- **Literal:** `\int_{a_1} \dotsi \int_{a_n}`
- **Inline:** $\int_{a_1} \dotsi \int_{a_n}$
- **Block:**

  ```math
  \int_{a_1} \dotsi \int_{a_n}
  ```

### `\dotsm`

Ellipsis appropriate for use between multiplicative factors.

- **Literal:** `x_1 x_2 \dotsm x_n`
- **Inline:** $x_1 x_2 \dotsm x_n$
- **Block:**

  ```math
  x_1 x_2 \dotsm x_n
  ```

### `\dotso`

Ellipsis for use in other contexts not covered by \dotsb, \dotsc, \dotsi, or \dotsm.

- **Literal:** `a_1 \dotso a_n`
- **Inline:** $a_1 \dotso a_n$
- **Block:**

  ```math
  a_1 \dotso a_n
  ```

### `\downarrow`

Downward arrow symbol (↓), used as a relation or delimiter.

- **Literal:** `\downarrow`
- **Inline:** $\downarrow$
- **Block:**

  ```math
  \downarrow
  ```

### `\ell`

Cursive lowercase letter l (ℓ), used to distinguish from the numeral 1 or uppercase I.

- **Literal:** `\ell`
- **Inline:** $\ell$
- **Block:**

  ```math
  \ell
  ```

### `\emptyset`

Empty set symbol (∅).

- **Literal:** `A \cap B = \emptyset`
- **Inline:** $A \cap B = \emptyset$
- **Block:**

  ```math
  A \cap B = \emptyset
  ```

### `\end`

Closes a LaTeX environment opened with \begin{env-name}. Must match the corresponding \begin.

- **Literal:** `\begin{pmatrix} a & b \\ c & d \end{pmatrix}`
- **Inline:** $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$
- **Block:**

  ```math
  \begin{pmatrix} a & b \\ c & d \end{pmatrix}
  ```

### `\enspace`

Produces a horizontal space of 0.5em (one en width).

- **Literal:** `a \enspace b`
- **Inline:** $a \enspace b$
- **Block:**

  ```math
  a \enspace b
  ```

### `\epsilon`

Lowercase Greek letter epsilon in its lunate form (ϵ). For the variant form, use \varepsilon.

- **Literal:** `\epsilon > 0`
- **Inline:** $\epsilon > 0$
- **Block:**

  ```math
  \epsilon > 0
  ```

### `\eqalign`

Aligns multiple equations at a single point (using &), with rows separated by \cr. Plain TeX alignment environment.

- **Literal:** `\eqalign{3x - 4y &= 5 \cr x + 7 &= -2y}`
- **Inline:** $\eqalign{3x - 4y &= 5 \cr x + 7 &= -2y}$
- **Block:**

  ```math
  \eqalign{3x - 4y &= 5 \cr x + 7 &= -2y}
  ```

### `\eqalignno`

Like \eqalign but allows equation numbers/tags on individual lines via a second & separator.

- **Literal:** `\eqalignno{3x - 4y &= 5 &(1) \cr x + 7 &= -2y &(2)}`
- **Inline:** $\eqalignno{3x - 4y &= 5 &(1) \cr x + 7 &= -2y &(2)}$
- **Block:**

  ```math
  \eqalignno{3x - 4y &= 5 &(1) \cr x + 7 &= -2y &(2)}
  ```

### `\equiv`

Equivalence/congruence relation symbol (≡).

- **Literal:** `a \equiv b \pmod{n}`
- **Inline:** $a \equiv b \pmod{n}$
- **Block:**

  ```math
  a \equiv b \pmod{n}
  ```

### `\eta`

Lowercase Greek letter eta (η).

- **Literal:** `\eta`
- **Inline:** $\eta$
- **Block:**

  ```math
  \eta
  ```

### `\exists`

Existential quantifier symbol (there exists). Displays as \u2203.

- **Literal:** `\exists x \in \mathbb{R}`
- **Inline:** $\exists x \in \mathbb{R}$
- **Block:**

  ```math
  \exists x \in \mathbb{R}
  ```

### `\fbox`

Places its argument in a framed rectangular box. Works in text mode.

- **Literal:** `\fbox{Hello}`
- **Inline:** $\fbox{Hello}$
- **Block:**

  ```math
  \fbox{Hello}
  ```

### `\flat`

Musical flat symbol (\u266d).

- **Literal:** `B\flat`
- **Inline:** $B\flat$
- **Block:**

  ```math
  B\flat
  ```

### `\forall`

Universal quantifier symbol (for all). Displays as \u2200.

- **Literal:** `\forall x > 0`
- **Inline:** $\forall x > 0$
- **Block:**

  ```math
  \forall x > 0
  ```

### `\frac`

Typesets a fraction with the first argument as numerator and the second as denominator. Size adapts to context (smaller inline, larger in display mode).

- **Literal:** `\frac{1}{\sqrt{2\pi\sigma}}`
- **Inline:** $\frac{1}{\sqrt{2\pi\sigma}}$
- **Block:**

  ```math
  \frac{1}{\sqrt{2\pi\sigma}}
  ```

### `\frak`

Switches to Fraktur (blackletter) font style for letters and digits within the current group.

- **Literal:** `{\frak ABC}`
- **Inline:** ${\frak ABC}$
- **Block:**

  ```math
  {\frak ABC}
  ```

### `\framebox`

Creates a framed box around text, with optional width and alignment arguments.

- **Literal:** `\framebox[2cm]{text}`
- **Inline:** $\framebox[2cm]{text}$
- **Block:**

  ```math
  \framebox[2cm]{text}
  ```

### `\frown`

Downward-curving arc relation symbol (\u2322).

- **Literal:** `a \frown b`
- **Inline:** $a \frown b$
- **Block:**

  ```math
  a \frown b
  ```

### `\gamma`

Lowercase Greek letter gamma (\u03b3).

- **Literal:** `\gamma + \delta`
- **Inline:** $\gamma + \delta$
- **Block:**

  ```math
  \gamma + \delta
  ```

### `\gcd`

Greatest common divisor operator. Renders as an upright 'gcd' in math.

- **Literal:** `\gcd(12, 18)`
- **Inline:** $\gcd(12, 18)$
- **Block:**

  ```math
  \gcd(12, 18)
  ```

### `\ge`

Greater than or equal to relation (\u2265). Synonym for \geq.

- **Literal:** `x \ge 0`
- **Inline:** $x \ge 0$
- **Block:**

  ```math
  x \ge 0
  ```

### `\geq`

Greater than or equal to relation (\u2265).

- **Literal:** `x \geq 0`
- **Inline:** $x \geq 0$
- **Block:**

  ```math
  x \geq 0
  ```

### `\gets`

Leftward assignment arrow (\u2190). Synonym for \leftarrow.

- **Literal:** `x \gets 5`
- **Inline:** $x \gets 5$
- **Block:**

  ```math
  x \gets 5
  ```

### `\gg`

Much greater than relation (\u226b).

- **Literal:** `n \gg 1`
- **Inline:** $n \gg 1$
- **Block:**

  ```math
  n \gg 1
  ```

### `\goodbreak`

Suggests a good line or page break at the current position (shorthand for \par\penalty-500).

- **Literal:** `a + b \goodbreak + c`
- **Inline:** $a + b \goodbreak + c$
- **Block:**

  ```math
  a + b \goodbreak + c
  ```

### `\grave`

Places a grave accent above its argument in math mode.

- **Literal:** `\grave{a}`
- **Inline:** $\grave{a}$
- **Block:**

  ```math
  \grave{a}
  ```

### `\gt`

Greater than symbol (>).

- **Literal:** `x \gt 0`
- **Inline:** $x \gt 0$
- **Block:**

  ```math
  x \gt 0
  ```

### `\hat`

Places a circumflex (hat) accent above its argument in math mode.

- **Literal:** `\hat{x}`
- **Inline:** $\hat{x}$
- **Block:**

  ```math
  \hat{x}
  ```

### `\hbar`

Reduced Planck constant (h-bar, \u210f), used in quantum mechanics.

- **Literal:** `E = \hbar \omega`
- **Inline:** $E = \hbar \omega$
- **Block:**

  ```math
  E = \hbar \omega
  ```

### `\hbox`

Plain TeX primitive that creates a horizontal box containing its argument in text (LR) mode.

- **Literal:** `\hbox{text}`
- **Inline:** $\hbox{text}$
- **Block:**

  ```math
  \hbox{text}
  ```

### `\hdashline`

Draws a horizontal dashed line across a row in a table or array environment.

- **Literal:** `\begin{array}{cc} a & b \\ \hdashline c & d \end{array}`
- **Inline:** $\begin{array}{cc} a & b \\ \hdashline c & d \end{array}$
- **Block:**

  ```math
  \begin{array}{cc} a & b \\ \hdashline c & d \end{array}
  ```

### `\heartsuit`

Heart card suit symbol (\u2661).

- **Literal:** `\heartsuit`
- **Inline:** $\heartsuit$
- **Block:**

  ```math
  \heartsuit
  ```

### `\hfil`

Inserts infinitely stretchable horizontal glue of order 1 (fil), expanding to fill available horizontal space.

- **Literal:** `left \hfil right`
- **Inline:** $left \hfil right$
- **Block:**

  ```math
  left \hfil right
  ```

### `\hfill`

Inserts infinitely stretchable horizontal glue of order 2 (fill), expanding to fill available horizontal space.

- **Literal:** `left \hfill right`
- **Inline:** $left \hfill right$
- **Block:**

  ```math
  left \hfill right
  ```

### `\hfilll`

Inserts infinitely stretchable horizontal glue of order 3 (filll), the highest order of TeX fill.

- **Literal:** `left \hfilll right`
- **Inline:** $left \hfilll right$
- **Block:**

  ```math
  left \hfilll right
  ```

### `\hline`

Draws a full-width horizontal line in a table or array environment.

- **Literal:** `\begin{array}{cc} a & b \\ \hline c & d \end{array}`
- **Inline:** $\begin{array}{cc} a & b \\ \hline c & d \end{array}$
- **Block:**

  ```math
  \begin{array}{cc} a & b \\ \hline c & d \end{array}
  ```

### `\hom`

Homomorphism operator. Renders as upright 'hom' in math.

- **Literal:** `\hom(A, B)`
- **Inline:** $\hom(A, B)$
- **Block:**

  ```math
  \hom(A, B)
  ```

### `\hookleftarrow`

Leftward arrow with a hook at the tail (\u21a9).

- **Literal:** `A \hookleftarrow B`
- **Inline:** $A \hookleftarrow B$
- **Block:**

  ```math
  A \hookleftarrow B
  ```

### `\hookrightarrow`

Rightward arrow with a hook at the tail (\u21aa), commonly used for injections.

- **Literal:** `A \hookrightarrow B`
- **Inline:** $A \hookrightarrow B$
- **Block:**

  ```math
  A \hookrightarrow B
  ```

### `\hphantom`

Creates horizontal space equal to the width of its argument without rendering the argument visibly.

- **Literal:** `\hphantom{xyz}`
- **Inline:** $\hphantom{xyz}$
- **Block:**

  ```math
  \hphantom{xyz}
  ```

### `\hsize`

Plain TeX primitive dimension parameter representing the current line width used for paragraph breaking.

- **Literal:** `\vbox{\hsize=10em x + y = z}`
- **Inline:** $\vbox{\hsize=10em x + y = z}$
- **Block:**

  ```math
  \vbox{\hsize=10em x + y = z}
  ```

### `\hskip`

Inserts a specified amount of horizontal glue (space) with optional stretch and shrink.

- **Literal:** `a\hskip 1em b`
- **Inline:** $a\hskip 1em b$
- **Block:**

  ```math
  a\hskip 1em b
  ```

### `\hspace`

Inserts a specified amount of horizontal space. The starred form \hspace* preserves space even at line breaks.

- **Literal:** `a\hspace{1em}b`
- **Inline:** $a\hspace{1em}b$
- **Block:**

  ```math
  a\hspace{1em}b
  ```

### `\huge`

Switches to a very large font size (20.74pt in 10pt/11pt mode, 24.88pt in 12pt mode).

- **Literal:** `{\huge Large text}`
- **Inline:** ${\huge Large text}$
- **Block:**

  ```math
  {\huge Large text}
  ```

### `\iddots`

Inverse diagonal dots (anti-diagonal ellipsis), slanting from lower-left to upper-right.

- **Literal:** `\begin{pmatrix} \iddots & & \\ & & \\ & & \ddots \end{pmatrix}`
- **Inline:** $\begin{pmatrix} \iddots & & \\ & & \\ & & \ddots \end{pmatrix}$
- **Block:**

  ```math
  \begin{pmatrix} \iddots & & \\ & & \\ & & \ddots \end{pmatrix}
  ```

### `\iff`

If and only if biconditional arrow (\u27fa), with extra spacing on both sides.

- **Literal:** `P \iff Q`
- **Inline:** $P \iff Q$
- **Block:**

  ```math
  P \iff Q
  ```

### `\iiint`

Triple integral operator (\u222d).

- **Literal:** `\iiint_V f\,dV`
- **Inline:** $\iiint_V f\,dV$
- **Block:**

  ```math
  \iiint_V f\,dV
  ```

### `\iint`

Double integral operator (\u222c).

- **Literal:** `\iint_D f\,dA`
- **Inline:** $\iint_D f\,dA$
- **Block:**

  ```math
  \iint_D f\,dA
  ```

### `\imath`

Dotless lowercase i, used when placing accents over the letter i in math mode.

- **Literal:** `\hat{\imath}`
- **Inline:** $\hat{\imath}$
- **Block:**

  ```math
  \hat{\imath}
  ```

### `\in`

Set membership relation (element of). Displays as \u2208.

- **Literal:** `x \in S`
- **Inline:** $x \in S$
- **Block:**

  ```math
  x \in S
  ```

### `\inf`

Infimum operator. Renders as upright 'inf' with limit-style placement in display mode.

- **Literal:** `\inf_{x > 0} f(x)`
- **Inline:** $\inf_{x > 0} f(x)$
- **Block:**

  ```math
  \inf_{x > 0} f(x)
  ```

### `\infty`

Infinity symbol (\u221e).

- **Literal:** `\lim_{x \to \infty} f(x)`
- **Inline:** $\lim_{x \to \infty} f(x)$
- **Block:**

  ```math
  \lim_{x \to \infty} f(x)
  ```

### `\int`

Integral operator (\u222b). Limits appear as subscript/superscript.

- **Literal:** `\int_0^1 f(x)\,dx`
- **Inline:** $\int_0^1 f(x)\,dx$
- **Block:**

  ```math
  \int_0^1 f(x)\,dx
  ```

### `\intop`

Integral operator variant with movable limits (limits placed above/below in display mode).

- **Literal:** `\intop_0^1 f(x)\,dx`
- **Inline:** $\intop_0^1 f(x)\,dx$
- **Block:**

  ```math
  \intop_0^1 f(x)\,dx
  ```

### `\iota`

Lowercase Greek letter iota (\u03b9).

- **Literal:** `\iota`
- **Inline:** $\iota$
- **Block:**

  ```math
  \iota
  ```

### `\it`

Switches to italic font style. Declaration form; affects the current group.

- **Literal:** `{\it italic text}`
- **Inline:** ${\it italic text}$
- **Block:**

  ```math
  {\it italic text}
  ```

### `\jmath`

Produces a dotless j, used when placing an accent on the letter j.

- **Literal:** `\hat{\jmath}`
- **Inline:** $\hat{\jmath}$
- **Block:**

  ```math
  \hat{\jmath}
  ```

### `\kappa`

Produces the lowercase Greek letter kappa (κ).

- **Literal:** `\kappa`
- **Inline:** $\kappa$
- **Block:**

  ```math
  \kappa
  ```

### `\ker`

Produces the kernel operator name 'ker' in upright roman font with proper math spacing.

- **Literal:** `\ker(T)`
- **Inline:** $\ker(T)$
- **Block:**

  ```math
  \ker(T)
  ```

### `\kern`

Inserts a horizontal space of the specified dimension. Negative values move backwards, enabling overlap.

- **Literal:** `a\kern{2em}b`
- **Inline:** $a\kern{2em}b$
- **Block:**

  ```math
  a\kern{2em}b
  ```

### `\label`

Creates a named label for cross-referencing an equation or environment.

- **Literal:** `\begin{equation} x=1 \label{eq:example} \end{equation}`
- **Inline:** $\begin{equation} x=1 \label{eq:example} \end{equation}$
- **Block:**

  ```math
  \begin{equation} x=1 \label{eq:example} \end{equation}
  ```

### `\lambda`

Produces the lowercase Greek letter lambda (λ).

- **Literal:** `\lambda`
- **Inline:** $\lambda$
- **Block:**

  ```math
  \lambda
  ```

### `\land`

Produces the logical AND symbol (∧). Synonym for \wedge.

- **Literal:** `p \land q`
- **Inline:** $p \land q$
- **Block:**

  ```math
  p \land q
  ```

### `\langle`

Produces a left angle bracket delimiter (⟨).

- **Literal:** `\langle x, y \rangle`
- **Inline:** $\langle x, y \rangle$
- **Block:**

  ```math
  \langle x, y \rangle
  ```

### `\large`

Switches to a larger font size (12pt in a 10pt document). Declaration form; not valid in math mode.

- **Literal:** `{\large large text}`
- **Inline:** ${\large large text}$
- **Block:**

  ```math
  {\large large text}
  ```

### `\lbrace`

Produces a left curly brace delimiter ({).

- **Literal:** `\lbrace x \rbrace`
- **Inline:** $\lbrace x \rbrace$
- **Block:**

  ```math
  \lbrace x \rbrace
  ```

### `\lbrack`

Produces a left square bracket delimiter ([).

- **Literal:** `\lbrack x \rbrack`
- **Inline:** $\lbrack x \rbrack$
- **Block:**

  ```math
  \lbrack x \rbrack
  ```

### `\lceil`

Produces a left ceiling bracket delimiter (⌈).

- **Literal:** `\lceil x \rceil`
- **Inline:** $\lceil x \rceil$
- **Block:**

  ```math
  \lceil x \rceil
  ```

### `\ldotp`

Produces a period (dot) treated as punctuation in math mode, with punctuation-class spacing.

- **Literal:** `f\ldotp g`
- **Inline:** $f\ldotp g$
- **Block:**

  ```math
  f\ldotp g
  ```

### `\ldots`

Produces a horizontal ellipsis of three dots on the baseline (...).

- **Literal:** `x_1, x_2, \ldots, x_n`
- **Inline:** $x_1, x_2, \ldots, x_n$
- **Block:**

  ```math
  x_1, x_2, \ldots, x_n
  ```

### `\le`

Produces the less-than-or-equal-to symbol (≤). Synonym for \leq.

- **Literal:** `a \le b`
- **Inline:** $a \le b$
- **Block:**

  ```math
  a \le b
  ```

### `\left`

Produces an auto-sized left delimiter. Must be paired with \right. The delimiter scales to fit the enclosed content.

- **Literal:** `\left( \frac{a}{b} \right)`
- **Inline:** $\left( \frac{a}{b} \right)$
- **Block:**

  ```math
  \left( \frac{a}{b} \right)
  ```

### `\leftarrow`

Produces a single left arrow (←). Synonym for \gets.

- **Literal:** `A \leftarrow B`
- **Inline:** $A \leftarrow B$
- **Block:**

  ```math
  A \leftarrow B
  ```

### `\leftharpoondown`

Produces a left harpoon with barb pointing downward (↽).

- **Literal:** `\leftharpoondown`
- **Inline:** $\leftharpoondown$
- **Block:**

  ```math
  \leftharpoondown
  ```

### `\leftharpoonup`

Produces a left harpoon with barb pointing upward (↼).

- **Literal:** `\leftharpoonup`
- **Inline:** $\leftharpoonup$
- **Block:**

  ```math
  \leftharpoonup
  ```

### `\leftrightarrow`

Produces a single bidirectional arrow (↔).

- **Literal:** `A \leftrightarrow B`
- **Inline:** $A \leftrightarrow B$
- **Block:**

  ```math
  A \leftrightarrow B
  ```

### `\leftroot`

Adjusts the horizontal position of the index in a radical. Positive values move the index left; negative values move it right.

- **Literal:** `\sqrt[\leftroot{-2}\uproot{2}3]{x}`
- **Inline:** $\sqrt[\leftroot{-2}\uproot{2}3]{x}$
- **Block:**

  ```math
  \sqrt[\leftroot{-2}\uproot{2}3]{x}
  ```

### `\leq`

Produces the less-than-or-equal-to symbol (≤). Synonym for \le.

- **Literal:** `a \leq b`
- **Inline:** $a \leq b$
- **Block:**

  ```math
  a \leq b
  ```

### `\leqalignno`

An equation alignment environment with optional equation tags/numbers placed on the left.

- **Literal:** `\leqalignno{ x &= 1 & (1) \cr y &= 2 }`
- **Inline:** $\leqalignno{ x &= 1 & (1) \cr y &= 2 }$
- **Block:**

  ```math
  \leqalignno{ x &= 1 & (1) \cr y &= 2 }
  ```

### `\lfloor`

Produces a left floor bracket delimiter (⌊).

- **Literal:** `\lfloor x \rfloor`
- **Inline:** $\lfloor x \rfloor$
- **Block:**

  ```math
  \lfloor x \rfloor
  ```

### `\lg`

Produces the logarithm-base-2 operator name 'lg' in upright roman font with proper math spacing.

- **Literal:** `\lg n`
- **Inline:** $\lg n$
- **Block:**

  ```math
  \lg n
  ```

### `\lgroup`

Produces a large left group bracket delimiter (⟮), used for grouping in large expressions.

- **Literal:** `\lgroup x \rgroup`
- **Inline:** $\lgroup x \rgroup$
- **Block:**

  ```math
  \lgroup x \rgroup
  ```

### `\lim`

Produces the limit operator 'lim' in upright roman font with proper math spacing.

- **Literal:** `\lim_{x \to \infty} f(x)`
- **Inline:** $\lim_{x \to \infty} f(x)$
- **Block:**

  ```math
  \lim_{x \to \infty} f(x)
  ```

### `\liminf`

Produces the limit inferior operator 'lim inf' in upright roman font with proper math spacing.

- **Literal:** `\liminf_{n \to \infty} a_n`
- **Inline:** $\liminf_{n \to \infty} a_n$
- **Block:**

  ```math
  \liminf_{n \to \infty} a_n
  ```

### `\limits`

Forces subscripts and superscripts to be placed above and below the preceding operator (limit-style placement), overriding the default inline positioning.

- **Literal:** `\sum\limits_{i=1}^{n} i`
- **Inline:** $\sum\limits_{i=1}^{n} i$
- **Block:**

  ```math
  \sum\limits_{i=1}^{n} i
  ```

### `\limsup`

Produces the limit superior operator 'lim sup' in upright roman font with proper math spacing.

- **Literal:** `\limsup_{n \to \infty} a_n`
- **Inline:** $\limsup_{n \to \infty} a_n$
- **Block:**

  ```math
  \limsup_{n \to \infty} a_n
  ```

### `\ll`

Produces the much-less-than symbol (≪).

- **Literal:** `a \ll b`
- **Inline:** $a \ll b$
- **Block:**

  ```math
  a \ll b
  ```

### `\llap`

Creates a zero-width box that overhangs to the left, allowing text or symbols to overlap leftward.

- **Literal:** `{=}\llap{/\,}`
- **Inline:** ${=}\llap{/\,}$
- **Block:**

  ```math
  {=}\llap{/\,}
  ```

### `\lmoustache`

Produces a left moustache bracket delimiter (⎰).

- **Literal:** `\lmoustache x \rmoustache`
- **Inline:** $\lmoustache x \rmoustache$
- **Block:**

  ```math
  \lmoustache x \rmoustache
  ```

### `\lnot`

Produces the logical NOT symbol (¬). Synonym for \neg.

- **Literal:** `\lnot p`
- **Inline:** $\lnot p$
- **Block:**

  ```math
  \lnot p
  ```

### `\longleftarrow`

Produces a long single left arrow (⟵).

- **Literal:** `A \longleftarrow B`
- **Inline:** $A \longleftarrow B$
- **Block:**

  ```math
  A \longleftarrow B
  ```

### `\longleftrightarrow`

Produces a long single bidirectional arrow (⟷).

- **Literal:** `A \longleftrightarrow B`
- **Inline:** $A \longleftrightarrow B$
- **Block:**

  ```math
  A \longleftrightarrow B
  ```

### `\longmapsto`

Produces a long maps-to arrow (⟼), used to define function mappings.

- **Literal:** `f \colon x \longmapsto x^2`
- **Inline:** $f \colon x \longmapsto x^2$
- **Block:**

  ```math
  f \colon x \longmapsto x^2
  ```

### `\longrightarrow`

Produces a long single-line right arrow (->), used for mappings and transformations over a long distance.

- **Literal:** `A \longrightarrow B`
- **Inline:** $A \longrightarrow B$
- **Block:**

  ```math
  A \longrightarrow B
  ```

### `\lor`

Produces the logical OR symbol (disjunction, ∨). Synonym for \vee.

- **Literal:** `P \lor Q`
- **Inline:** $P \lor Q$
- **Block:**

  ```math
  P \lor Q
  ```

### `\lower`

TeX primitive that lowers the following box by a specified dimension. Syntax: \lower <dimen> <box>.

- **Literal:** `a\lower2pt\hbox{b}`
- **Inline:** $a\lower2pt\hbox{b}$
- **Block:**

  ```math
  a\lower2pt\hbox{b}
  ```

### `\lt`

Produces the less-than symbol (<). Equivalent to the < character in math mode.

- **Literal:** `a \lt b`
- **Inline:** $a \lt b$
- **Block:**

  ```math
  a \lt b
  ```

### `\makebox`

Creates a box of specified width with optionally aligned content. Syntax: \makebox[width][position]{text}.

- **Literal:** `\makebox[2cm]{text}`
- **Inline:** $\makebox[2cm]{text}$
- **Block:**

  ```math
  \makebox[2cm]{text}
  ```

### `\mapsto`

Produces the maps-to arrow (↦), used in function notation to indicate what element is sent to what element.

- **Literal:** `f: x \mapsto x^2`
- **Inline:** $f: x \mapsto x^2$
- **Block:**

  ```math
  f: x \mapsto x^2
  ```

### `\mathbf`

Switches to bold font in math mode. Commonly used for vectors and matrices.

- **Literal:** `\mathbf{v} = (x, y, z)`
- **Inline:** $\mathbf{v} = (x, y, z)$
- **Block:**

  ```math
  \mathbf{v} = (x, y, z)
  ```

### `\mathbfcal`

Applies bold calligraphic font style to the argument in math mode.

- **Literal:** `\mathbfcal{A}`
- **Inline:** $\mathbfcal{A}$
- **Block:**

  ```math
  \mathbfcal{A}
  ```

### `\mathbffrak`

Applies bold fraktur font style to the argument in math mode.

- **Literal:** `\mathbffrak{g}`
- **Inline:** $\mathbffrak{g}$
- **Block:**

  ```math
  \mathbffrak{g}
  ```

### `\mathbfit`

Applies bold italic font style to the argument in math mode.

- **Literal:** `\mathbfit{x}`
- **Inline:** $\mathbfit{x}$
- **Block:**

  ```math
  \mathbfit{x}
  ```

### `\mathbfscr`

Applies bold script font style to the argument in math mode.

- **Literal:** `\mathbfscr{A}`
- **Inline:** $\mathbfscr{A}$
- **Block:**

  ```math
  \mathbfscr{A}
  ```

### `\mathbfsf`

Applies bold sans-serif font style to the argument in math mode.

- **Literal:** `\mathbfsf{A}`
- **Inline:** $\mathbfsf{A}$
- **Block:**

  ```math
  \mathbfsf{A}
  ```

### `\mathbfsfit`

Applies bold sans-serif italic font style to the argument in math mode.

- **Literal:** `\mathbfsfit{x}`
- **Inline:** $\mathbfsfit{x}$
- **Block:**

  ```math
  \mathbfsfit{x}
  ```

### `\mathbfsfup`

Applies bold sans-serif upright font style to the argument in math mode.

- **Literal:** `\mathbfsfup{A}`
- **Inline:** $\mathbfsfup{A}$
- **Block:**

  ```math
  \mathbfsfup{A}
  ```

### `\mathbfup`

Applies bold upright (non-italic) font style to the argument in math mode.

- **Literal:** `\mathbfup{A}`
- **Inline:** $\mathbfup{A}$
- **Block:**

  ```math
  \mathbfup{A}
  ```

### `\mathbin`

Declares the content as a binary operator, applying the correct spacing on both sides as would be used for operators like + or -.

- **Literal:** `a \mathbin{\star} b`
- **Inline:** $a \mathbin{\star} b$
- **Block:**

  ```math
  a \mathbin{\star} b
  ```

### `\mathcal`

Applies calligraphic (script) font style to letters in math mode. Typically used for sets, categories, and transforms.

- **Literal:** `\mathcal{F}(\omega)`
- **Inline:** $\mathcal{F}(\omega)$
- **Block:**

  ```math
  \mathcal{F}(\omega)
  ```

### `\mathchoice`

Selects one of four math expressions based on the current display style (display, text, script, or scriptscript).

- **Literal:** `\mathchoice{D}{T}{S}{SS}`
- **Inline:** $\mathchoice{D}{T}{S}{SS}$
- **Block:**

  ```math
  \mathchoice{D}{T}{S}{SS}
  ```

### `\mathclose`

Declares the content as a closing delimiter, applying the correct spacing as used after closing brackets or parentheses.

- **Literal:** `\mathopen{[} x \mathclose{]}`
- **Inline:** $\mathopen{[} x \mathclose{]}$
- **Block:**

  ```math
  \mathopen{[} x \mathclose{]}
  ```

### `\mathfrak`

Applies Fraktur (German Gothic) font style in math mode. Commonly used for Lie algebras and ideals.

- **Literal:** `\mathfrak{g}`
- **Inline:** $\mathfrak{g}$
- **Block:**

  ```math
  \mathfrak{g}
  ```

### `\mathinner`

Declares the content as an inner atom (like an ellipsis), applying inner atom spacing rules around it.

- **Literal:** `a \mathinner{\cdots} b`
- **Inline:** $a \mathinner{\cdots} b$
- **Block:**

  ```math
  a \mathinner{\cdots} b
  ```

### `\mathit`

Applies italic font style in math mode, with natural word spacing. Useful for multi-letter variable names.

- **Literal:** `\mathit{var}`
- **Inline:** $\mathit{var}$
- **Block:**

  ```math
  \mathit{var}
  ```

### `\mathnormal`

Applies the default math font (normal math italic) style. Useful to reset font inside another font declaration.

- **Literal:** `{\mathbf{A} \mathnormal{x}}`
- **Inline:** ${\mathbf{A} \mathnormal{x}}$
- **Block:**

  ```math
  {\mathbf{A} \mathnormal{x}}
  ```

### `\mathop`

Declares the content as a large operator, giving it operator spacing and enabling limits (sub/superscripts above/below in display style).

- **Literal:** `\mathop{\star}_{i=1}^{n}`
- **Inline:** $\mathop{\star}_{i=1}^{n}$
- **Block:**

  ```math
  \mathop{\star}_{i=1}^{n}
  ```

### `\mathopen`

Declares the content as an opening delimiter, applying the correct spacing as used before opening brackets or parentheses.

- **Literal:** `\mathopen{[} x \mathclose{]}`
- **Inline:** $\mathopen{[} x \mathclose{]}$
- **Block:**

  ```math
  \mathopen{[} x \mathclose{]}
  ```

### `\mathord`

Declares the content as an ordinary symbol, overriding any other spacing class it might have.

- **Literal:** `1\mathord{,}234`
- **Inline:** $1\mathord{,}234$
- **Block:**

  ```math
  1\mathord{,}234
  ```

### `\mathpunct`

Declares the content as a punctuation symbol, applying punctuation spacing (thin space after in most contexts).

- **Literal:** `A\mathpunct{,} B`
- **Inline:** $A\mathpunct{,} B$
- **Block:**

  ```math
  A\mathpunct{,} B
  ```

### `\mathrel`

Declares the content as a relation symbol, applying relation spacing (thicker space on both sides).

- **Literal:** `a \mathrel{\#} b`
- **Inline:** $a \mathrel{\#} b$
- **Block:**

  ```math
  a \mathrel{\#} b
  ```

### `\mathrm`

Applies roman (upright, non-italic) font style in math mode. Used for function names, units, and text within math.

- **Literal:** `\mathrm{d}x`
- **Inline:** $\mathrm{d}x$
- **Block:**

  ```math
  \mathrm{d}x
  ```

### `\mathscr`

Applies script (calligraphic) font style in math mode. Similar to \mathcal but typically a different font.

- **Literal:** `\mathscr{L}`
- **Inline:** $\mathscr{L}$
- **Block:**

  ```math
  \mathscr{L}
  ```

### `\mathsf`

Applies sans-serif font style in math mode.

- **Literal:** `\mathsf{Category}`
- **Inline:** $\mathsf{Category}$
- **Block:**

  ```math
  \mathsf{Category}
  ```

### `\mathsfit`

Applies sans-serif italic font style in math mode.

- **Literal:** `\mathsfit{x}`
- **Inline:** $\mathsfit{x}$
- **Block:**

  ```math
  \mathsfit{x}
  ```

### `\mathsfup`

Applies sans-serif upright font style in math mode.

- **Literal:** `\mathsfup{A}`
- **Inline:** $\mathsfup{A}$
- **Block:**

  ```math
  \mathsfup{A}
  ```

### `\mathstrut`

Inserts an invisible vertical strut matching the height of an open parenthesis but with no width, used to make radicals and other tall structures uniform in height.

- **Literal:** `\sqrt{x\mathstrut} + \sqrt{x^i\mathstrut}`
- **Inline:** $\sqrt{x\mathstrut} + \sqrt{x^i\mathstrut}$
- **Block:**

  ```math
  \sqrt{x\mathstrut} + \sqrt{x^i\mathstrut}
  ```

### `\mathtt`

Applies typewriter (monospace) font style in math mode.

- **Literal:** `\mathtt{code}`
- **Inline:** $\mathtt{code}$
- **Block:**

  ```math
  \mathtt{code}
  ```

### `\mathup`

Applies upright (non-italic) font style in math mode. Similar to \mathrm but may use a different upright font.

- **Literal:** `\mathup{A}`
- **Inline:** $\mathup{A}$
- **Block:**

  ```math
  \mathup{A}
  ```

### `\matrix`

Creates a matrix-like structure using plain TeX syntax with & for column separators and \cr for row separators.

- **Literal:** `\matrix{a & b \cr c & d}`
- **Inline:** $\matrix{a & b \cr c & d}$
- **Block:**

  ```math
  \matrix{a & b \cr c & d}
  ```

### `\max`

Produces the maximum operator in roman font with proper math spacing. In display style, subscripts appear below.

- **Literal:** `\max_{x \in S} f(x)`
- **Inline:** $\max_{x \in S} f(x)$
- **Block:**

  ```math
  \max_{x \in S} f(x)
  ```

### `\mbox`

Creates a box containing text typeset in LR (left-to-right) mode, preventing line breaks. The box is sized to fit the text.

- **Literal:** `x = 1 \mbox{ if } y > 0`
- **Inline:** $x = 1 \mbox{ if } y > 0$
- **Block:**

  ```math
  x = 1 \mbox{ if } y > 0
  ```

### `\mid`

Produces a vertical bar symbol sized as a relation, used for divisibility and set-builder notation.

- **Literal:** `\{x \mid x > 0\}`
- **Inline:** $\{x \mid x > 0\}$
- **Block:**

  ```math
  \{x \mid x > 0\}
  ```

### `\middle`

Places a delimiter in the middle of a \left...\right expression, automatically sized to match the surrounding delimiters.

- **Literal:** `P\left(A \middle\vert B\right)`
- **Inline:** $P\left(A \middle\vert B\right)$
- **Block:**

  ```math
  P\left(A \middle\vert B\right)
  ```

### `\min`

Produces the minimum operator in roman font with proper math spacing. In display style, subscripts appear below.

- **Literal:** `\min_{n \geq 1} a_n`
- **Inline:** $\min_{n \geq 1} a_n$
- **Block:**

  ```math
  \min_{n \geq 1} a_n
  ```

### `\mit`

Applies math italic font style. An older alias for \mathit.

- **Literal:** `{\mit ABC}`
- **Inline:** ${\mit ABC}$
- **Block:**

  ```math
  {\mit ABC}
  ```

### `\mkern`

Inserts horizontal spacing in math mode measured in math units (mu). One mu is 1/18 of an em in the current math font size.

- **Literal:** `a\mkern18mu b`
- **Inline:** $a\mkern18mu b$
- **Block:**

  ```math
  a\mkern18mu b
  ```

### `\mmlToken`

MathJax-specific non-standard macro that creates a MathML token element directly with optional attributes. Syntax: \mmlToken{element}[attributes]{content}.

- **Literal:** `\mmlToken{mo}[linebreak="goodbreak"]{}`
- **Inline:** $\mmlToken{mo}[linebreak="goodbreak"]{}$
- **Block:**

  ```math
  \mmlToken{mo}[linebreak="goodbreak"]{}
  ```

### `\mod`

Produces the word 'mod' with appropriate spacing for use in modular arithmetic expressions. Unlike \bmod, \mod includes extra space before the word.

- **Literal:** `a \equiv b \mod n`
- **Inline:** $a \equiv b \mod n$
- **Block:**

  ```math
  a \equiv b \mod n
  ```

### `\models`

Produces the 'models' or 'satisfies' relation symbol (U+22A7, double turnstile). Used in logic to denote semantic entailment.

- **Literal:** `A \models B`
- **Inline:** $A \models B$
- **Block:**

  ```math
  A \models B
  ```

### `\moveleft`

Moves the following box to the left by a given dimension. Takes a dimension and a box argument.

- **Literal:** `\moveleft{10pt}{x}`
- **Inline:** $\moveleft{10pt}{x}$
- **Block:**

  ```math
  \moveleft{10pt}{x}
  ```

### `\moveright`

Moves the following box to the right by a given dimension. Takes a dimension and a box argument.

- **Literal:** `\moveright{10pt}{x}`
- **Inline:** $\moveright{10pt}{x}$
- **Block:**

  ```math
  \moveright{10pt}{x}
  ```

### `\mp`

Produces the minus-or-plus sign (U+2213, ∓). The complement of \pm (plus-or-minus).

- **Literal:** `\cos(\theta \mp \phi)`
- **Inline:** $\cos(\theta \mp \phi)$
- **Block:**

  ```math
  \cos(\theta \mp \phi)
  ```

### `\mskip`

Inserts horizontal spacing in math mode using math units (mu). Similar to \mkern but specified with \mskip syntax.

- **Literal:** `a\mskip{18mu}b`
- **Inline:** $a\mskip{18mu}b$
- **Block:**

  ```math
  a\mskip{18mu}b
  ```

### `\mspace`

Inserts horizontal spacing in math mode using math units (mu). Similar to \hspace but restricted to math mode.

- **Literal:** `a\mspace{18mu}b`
- **Inline:** $a\mspace{18mu}b$
- **Block:**

  ```math
  a\mspace{18mu}b
  ```

### `\mu`

Produces the lowercase Greek letter mu (U+03BC, μ).

- **Literal:** `\mu = 3.14`
- **Inline:** $\mu = 3.14$
- **Block:**

  ```math
  \mu = 3.14
  ```

### `\nabla`

Produces the nabla (del) symbol (U+2207, ∇), used for the gradient, divergence, curl, and Laplacian operators in vector calculus.

- **Literal:** `\nabla f`
- **Inline:** $\nabla f$
- **Block:**

  ```math
  \nabla f
  ```

### `\natural`

Produces the musical natural sign (U+266E, ♮), used in music notation to cancel a sharp or flat.

- **Literal:** `\flat \natural \sharp`
- **Inline:** $\flat \natural \sharp$
- **Block:**

  ```math
  \flat \natural \sharp
  ```

### `\ne`

Produces the not-equal-to relation symbol (U+2260, ≠). Equivalent to \neq.

- **Literal:** `a \ne b`
- **Inline:** $a \ne b$
- **Block:**

  ```math
  a \ne b
  ```

### `\nearrow`

Produces a northeast arrow (U+2197, ↗), pointing up and to the right.

- **Literal:** `f: A \nearrow B`
- **Inline:** $f: A \nearrow B$
- **Block:**

  ```math
  f: A \nearrow B
  ```

### `\neg`

Produces the logical negation symbol (U+00AC, ¬). Also used for logical NOT.

- **Literal:** `\neg P \lor Q`
- **Inline:** $\neg P \lor Q$
- **Block:**

  ```math
  \neg P \lor Q
  ```

### `\negthinspace`

Inserts a negative thin space (backs up by 3/18 em). Equivalent to \!. Used to tighten spacing between adjacent symbols.

- **Literal:** `\int\!\!\int f\,dx\,dy`
- **Inline:** $\int\!\!\int f\,dx\,dy$
- **Block:**

  ```math
  \int\!\!\int f\,dx\,dy
  ```

### `\neq`

Produces the not-equal-to relation symbol (U+2260, ≠). Equivalent to \ne.

- **Literal:** `a \neq b`
- **Inline:** $a \neq b$
- **Block:**

  ```math
  a \neq b
  ```

### `\newcolumntype`

Defines a new column type for use in tabular/array environments, assigning a shorthand letter to a column specification.

- **Literal:** `\newcolumntype{C}{>{\centering}X}`
- **Inline:** $\newcolumntype{C}{>{\centering}X}$
- **Block:**

  ```math
  \newcolumntype{C}{>{\centering}X}
  ```

### `\newline`

Inserts a line break in display math or alignment environments, similar to \\.

- **Literal:** `\begin{aligned} x &= 1 \newline y &= 2 \end{aligned}`
- **Inline:** $\begin{aligned} x &= 1 \newline y &= 2 \end{aligned}$
- **Block:**

  ```math
  \begin{aligned} x &= 1 \newline y &= 2 \end{aligned}
  ```

### `\ni`

Produces the 'contains as member' relation symbol (U+220B, ∋), the reverse of \in (element of).

- **Literal:** `S \ni x`
- **Inline:** $S \ni x$
- **Block:**

  ```math
  S \ni x
  ```

### `\nobreak`

Prevents a line break at the current position. Hints to the line-breaking algorithm that no break should occur here.

- **Literal:** `a + \nobreak b`
- **Inline:** $a + \nobreak b$
- **Block:**

  ```math
  a + \nobreak b
  ```

### `\nolimits`

Modifier that forces subscripts and superscripts on an operator to appear as inline sub/superscripts rather than as limits above/below (overriding the default for large operators).

- **Literal:** `\sum\nolimits_{i=1}^{n} i`
- **Inline:** $\sum\nolimits_{i=1}^{n} i$
- **Block:**

  ```math
  \sum\nolimits_{i=1}^{n} i
  ```

### `\nonscript`

Causes the immediately following spacing command to be ignored when in script or scriptscript style (i.e., in subscripts/superscripts). Used to suppress extra space in smaller math styles.

- **Literal:** `a\nonscript\;b`
- **Inline:** $a\nonscript\;b$
- **Block:**

  ```math
  a\nonscript\;b
  ```

### `\nonumber`

Suppresses the equation number for the current line in a numbered equation environment such as 'equation' or 'align'.

- **Literal:** `\begin{align} x &= 1 \nonumber \\ y &= 2 \end{align}`
- **Inline:** $\begin{align} x &= 1 \nonumber \\ y &= 2 \end{align}$
- **Block:**

  ```math
  \begin{align} x &= 1 \nonumber \\ y &= 2 \end{align}
  ```

### `\normalsize`

Sets the font size to the normal document size (scale 1.0). Used to revert to the default text size after using a size-changing command.

- **Literal:** `{\large A} \normalsize B`
- **Inline:** ${\large A} \normalsize B$
- **Block:**

  ```math
  {\large A} \normalsize B
  ```

### `\not`

Negation prefix that overlays a slash through the following symbol, creating a negated version of a relation or operator.

- **Literal:** `a \not= b`
- **Inline:** $a \not= b$
- **Block:**

  ```math
  a \not= b
  ```

### `\notChar`

Produces the 'big solidus' or 'not' character (U+29F8, ⧸), a large forward slash used as a negation character.

- **Literal:** `\notChar`
- **Inline:** $\notChar$
- **Block:**

  ```math
  \notChar
  ```

### `\notin`

Produces the 'not an element of' relation symbol (U+2209, ∉).

- **Literal:** `x \notin S`
- **Inline:** $x \notin S$
- **Block:**

  ```math
  x \notin S
  ```

### `\nu`

Produces the lowercase Greek letter nu (U+03BD, ν).

- **Literal:** `\nu = c / \lambda`
- **Inline:** $\nu = c / \lambda$
- **Block:**

  ```math
  \nu = c / \lambda
  ```

### `\nwarrow`

Produces a northwest arrow (U+2196, ↖), pointing up and to the left.

- **Literal:** `A \nwarrow B`
- **Inline:** $A \nwarrow B$
- **Block:**

  ```math
  A \nwarrow B
  ```

### `\odot`

Produces the circled dot operator (U+2299, ⊙). Used as a binary operator in various mathematical contexts including direct product and Hadamard product.

- **Literal:** `A \odot B`
- **Inline:** $A \odot B$
- **Block:**

  ```math
  A \odot B
  ```

### `\oiiint`

Produces a closed triple surface integral symbol (U+2230, ∰), used for volume integrals over closed surfaces.

- **Literal:** `\oiiint_S \mathbf{F} \cdot d\mathbf{S}`
- **Inline:** $\oiiint_S \mathbf{F} \cdot d\mathbf{S}$
- **Block:**

  ```math
  \oiiint_S \mathbf{F} \cdot d\mathbf{S}
  ```

### `\oiint`

Produces a closed double surface integral symbol (U+222F, ∯), used for surface integrals over closed surfaces.

- **Literal:** `\oiint_S \mathbf{F} \cdot d\mathbf{A}`
- **Inline:** $\oiint_S \mathbf{F} \cdot d\mathbf{A}$
- **Block:**

  ```math
  \oiint_S \mathbf{F} \cdot d\mathbf{A}
  ```

### `\oint`

Produces the contour integral symbol (U+222E, ∮), used for line integrals around closed curves.

- **Literal:** `\oint_C f(z)\,dz`
- **Inline:** $\oint_C f(z)\,dz$
- **Block:**

  ```math
  \oint_C f(z)\,dz
  ```

### `\ointop`

Produces the contour integral symbol (U+222E, ∮) as a large operator with movable limits (limits appear above/below in display style). Variant of \oint with limit-placement behavior.

- **Literal:** `\ointop_C f(z)\,dz`
- **Inline:** $\ointop_C f(z)\,dz$
- **Block:**

  ```math
  \ointop_C f(z)\,dz
  ```

### `\oldstyle`

Switches to old-style (text figure) number rendering. Numbers displayed in old-style have varying heights and descenders, as in traditional typography.

- **Literal:** `{\oldstyle 1234567890}`
- **Inline:** ${\oldstyle 1234567890}$
- **Block:**

  ```math
  {\oldstyle 1234567890}
  ```

### `\omega`

Produces the lowercase Greek letter omega (U+03C9, ω).

- **Literal:** `\omega = 2\pi f`
- **Inline:** $\omega = 2\pi f$
- **Block:**

  ```math
  \omega = 2\pi f
  ```

### `\omicron`

Produces the lowercase Greek letter omicron (U+03BF, ο). Since omicron is visually identical to the Latin letter 'o', it is rarely used in standard LaTeX but provided explicitly in MathJax.

- **Literal:** `\omicron`
- **Inline:** $\omicron$
- **Block:**

  ```math
  \omicron
  ```

### `\ominus`

Produces the circled minus operator (U+2296, ⊖). Used as a binary operator for symmetric difference or other algebraic operations.

- **Literal:** `A \ominus B`
- **Inline:** $A \ominus B$
- **Block:**

  ```math
  A \ominus B
  ```

### `\oplus`

Produces the circled plus operator (U+2295, ⊕). Used for direct sum of vector spaces, XOR in logic, and other algebraic operations.

- **Literal:** `V \oplus W`
- **Inline:** $V \oplus W$
- **Block:**

  ```math
  V \oplus W
  ```

### `\oslash`

Produces the circled division slash operator (U+2298, ⊘). Used as a binary operator in various algebraic contexts.

- **Literal:** `A \oslash B`
- **Inline:** $A \oslash B$
- **Block:**

  ```math
  A \oslash B
  ```

### `\otimes`

Produces the circled times (tensor product) operator (U+2297, ⊗). Used for tensor products, Kronecker products, and other operations.

- **Literal:** `V \otimes W`
- **Inline:** $V \otimes W$
- **Block:**

  ```math
  V \otimes W
  ```

### `\over`

TeX primitive for producing a fraction. Written between numerator and denominator: {numerator \over denominator}. Equivalent in output to \frac{numerator}{denominator}.

- **Literal:** `{a+b \over c+d}`
- **Inline:** ${a+b \over c+d}$
- **Block:**

  ```math
  {a+b \over c+d}
  ```

### `\overbrace`

Places an overbrace (U+23DE, top curly bracket) above the argument. Often combined with a superscript to add a label above the brace.

- **Literal:** `\overbrace{a+b+c}^{n \text{ terms}}`
- **Inline:** $\overbrace{a+b+c}^{n \text{ terms}}$
- **Block:**

  ```math
  \overbrace{a+b+c}^{n \text{ terms}}
  ```

### `\overleftarrow`

Places a left-pointing arrow (U+2190, ←) above the argument, stretching to fit the width of the content.

- **Literal:** `\overleftarrow{AB}`
- **Inline:** $\overleftarrow{AB}$
- **Block:**

  ```math
  \overleftarrow{AB}
  ```

### `\overleftrightarrow`

Places a bidirectional (left-right) arrow (U+2194, ↔) above the argument, stretching to fit the width of the content.

- **Literal:** `\overleftrightarrow{AB}`
- **Inline:** $\overleftrightarrow{AB}$
- **Block:**

  ```math
  \overleftrightarrow{AB}
  ```

### `\overline`

Draws a horizontal line (vinculum) above the argument. Used for complex conjugates, set complement notation, and over-bar accents.

- **Literal:** `\overline{z}`
- **Inline:** $\overline{z}$
- **Block:**

  ```math
  \overline{z}
  ```

### `\overparen`

Places a parenthesis-like arc over the argument.

- **Literal:** `\overparen{AB}`
- **Inline:** $\overparen{AB}$
- **Block:**

  ```math
  \overparen{AB}
  ```

### `\overrightarrow`

Draws a right-pointing arrow over the argument, used to denote vectors.

- **Literal:** `\overrightarrow{AB}`
- **Inline:** $\overrightarrow{AB}$
- **Block:**

  ```math
  \overrightarrow{AB}
  ```

### `\overset`

Places the first argument above the second argument as a superscript-style decoration.

- **Literal:** `\overset{!}{=}`
- **Inline:** $\overset{!}{=}$
- **Block:**

  ```math
  \overset{!}{=}
  ```

### `\overunderset`

Places one element above and another below a base symbol.

- **Literal:** `\overunderset{\sup}{\inf}{A}`
- **Inline:** $\overunderset{\sup}{\inf}{A}$
- **Block:**

  ```math
  \overunderset{\sup}{\inf}{A}
  ```

### `\overwithdelims`

General TeX primitive for building fractions with specified left and right enclosing delimiters.

- **Literal:** `{n \overwithdelims() k}`
- **Inline:** ${n \overwithdelims() k}$
- **Block:**

  ```math
  {n \overwithdelims() k}
  ```

### `\owns`

Produces the 'contains as member' relation symbol (reflected membership epsilon, \ni). Indicates a set owns an element.

- **Literal:** `A \owns x`
- **Inline:** $A \owns x$
- **Block:**

  ```math
  A \owns x
  ```

### `\parallel`

Produces the parallel relation symbol (double vertical lines, \|).

- **Literal:** `\ell_1 \parallel \ell_2`
- **Inline:** $\ell_1 \parallel \ell_2$
- **Block:**

  ```math
  \ell_1 \parallel \ell_2
  ```

### `\parbox`

Creates a box of specified width containing paragraph text in text mode. Not intended for multi-paragraph content.

- **Literal:** `\parbox{5em}{short text}`
- **Inline:** $\parbox{5em}{short text}$
- **Block:**

  ```math
  \parbox{5em}{short text}
  ```

### `\partial`

Produces the partial differential symbol (\u2202), used in partial derivatives.

- **Literal:** `\frac{\partial f}{\partial x}`
- **Inline:** $\frac{\partial f}{\partial x}$
- **Block:**

  ```math
  \frac{\partial f}{\partial x}
  ```

### `\perp`

Produces the perpendicular relation symbol (up tack, \u22a5).

- **Literal:** `\ell_1 \perp \ell_2`
- **Inline:** $\ell_1 \perp \ell_2$
- **Block:**

  ```math
  \ell_1 \perp \ell_2
  ```

### `\phantom`

Creates an invisible box with the same dimensions (width, height, depth) as the argument, reserving space without displaying content.

- **Literal:** `\Gamma^{\phantom{i}j}_{i\phantom{j}k}`
- **Inline:** $\Gamma^{\phantom{i}j}_{i\phantom{j}k}$
- **Block:**

  ```math
  \Gamma^{\phantom{i}j}_{i\phantom{j}k}
  ```

### `\phi`

Produces the lowercase Greek letter phi (\u03d5).

- **Literal:** `\phi`
- **Inline:** $\phi$
- **Block:**

  ```math
  \phi
  ```

### `\pi`

Produces the lowercase Greek letter pi (\u03c0).

- **Literal:** `\pi \approx 3.14159`
- **Inline:** $\pi \approx 3.14159$
- **Block:**

  ```math
  \pi \approx 3.14159
  ```

### `\pm`

Produces the plus-or-minus binary operator symbol (\u00b1).

- **Literal:** `x = 5 \pm 2`
- **Inline:** $x = 5 \pm 2$
- **Block:**

  ```math
  x = 5 \pm 2
  ```

### `\pmatrix`

Creates a matrix enclosed in parentheses. In MathJax, used as \pmatrix{...} with & for columns and \\ for rows.

- **Literal:** `\pmatrix{a & b \\ c & d}`
- **Inline:** $\pmatrix{a & b \\ c & d}$
- **Block:**

  ```math
  \pmatrix{a & b \\ c & d}
  ```

### `\pmb`

Poor man's bold: produces a bold effect by typesetting the argument multiple times with slight offsets.

- **Literal:** `\pmb{\mu}`
- **Inline:** $\pmb{\mu}$
- **Block:**

  ```math
  \pmb{\mu}
  ```

### `\pmod`

Produces a parenthesized modulo expression with proper spacing, e.g. (mod n).

- **Literal:** `a \equiv b \pmod{n}`
- **Inline:** $a \equiv b \pmod{n}$
- **Block:**

  ```math
  a \equiv b \pmod{n}
  ```

### `\pod`

Produces a parenthesized expression (without the word 'mod'), used for parenthetical modular annotations.

- **Literal:** `x \pod{a}`
- **Inline:** $x \pod{a}$
- **Block:**

  ```math
  x \pod{a}
  ```

### `\prec`

Produces the 'precedes' relation symbol (\u227a) used in ordered sets.

- **Literal:** `a \prec b`
- **Inline:** $a \prec b$
- **Block:**

  ```math
  a \prec b
  ```

### `\preceq`

Produces the 'precedes or equals' relation symbol (\u2aaf).

- **Literal:** `a \preceq b`
- **Inline:** $a \preceq b$
- **Block:**

  ```math
  a \preceq b
  ```

### `\prime`

Produces the prime symbol (\u2032), typically used as a superscript to denote derivative or minute.

- **Literal:** `f^{\prime}(x)`
- **Inline:** $f^{\prime}(x)$
- **Block:**

  ```math
  f^{\prime}(x)
  ```

### `\prod`

Produces the product operator symbol (\u220f) with limits above and below in display mode.

- **Literal:** `\prod_{i=1}^{n} a_i`
- **Inline:** $\prod_{i=1}^{n} a_i$
- **Block:**

  ```math
  \prod_{i=1}^{n} a_i
  ```

### `\propto`

Produces the 'proportional to' relation symbol (\u221d).

- **Literal:** `y \propto x`
- **Inline:** $y \propto x$
- **Block:**

  ```math
  y \propto x
  ```

### `\psi`

Produces the lowercase Greek letter psi (\u03c8).

- **Literal:** `\psi(x)`
- **Inline:** $\psi(x)$
- **Block:**

  ```math
  \psi(x)
  ```

### `\qquad`

Produces a double-quad horizontal space of 2em (36mu), twice the width of \quad.

- **Literal:** `a \qquad b`
- **Inline:** $a \qquad b$
- **Block:**

  ```math
  a \qquad b
  ```

### `\quad`

Produces a quad horizontal space of 1em (18mu). Commonly used to separate equations or expressions.

- **Literal:** `a \quad b`
- **Inline:** $a \quad b$
- **Block:**

  ```math
  a \quad b
  ```

### `\raise`

Raises (or lowers, with a negative value) a box by the specified dimension.

- **Literal:** `\raise 2pt {x}`
- **Inline:** $\raise 2pt {x}$
- **Block:**

  ```math
  \raise 2pt {x}
  ```

### `\rangle`

Produces a right angle bracket (right chevron, \u27e9) used as a closing delimiter.

- **Literal:** `\langle x, y \rangle`
- **Inline:** $\langle x, y \rangle$
- **Block:**

  ```math
  \langle x, y \rangle
  ```

### `\rbrace`

Produces a right curly brace (}) as a delimiter in math mode.

- **Literal:** `\lbrace x \mid x > 0 \rbrace`
- **Inline:** $\lbrace x \mid x > 0 \rbrace$
- **Block:**

  ```math
  \lbrace x \mid x > 0 \rbrace
  ```

### `\rbrack`

Produces a right square bracket (]) as a delimiter in math mode.

- **Literal:** `[a, b\rbrack`
- **Inline:** $[a, b\rbrack$
- **Block:**

  ```math
  [a, b\rbrack
  ```

### `\rceil`

Produces the right ceiling bracket delimiter (\u2309).

- **Literal:** `\lceil x \rceil`
- **Inline:** $\lceil x \rceil$
- **Block:**

  ```math
  \lceil x \rceil
  ```

### `\ref`

Produces the number assigned to a labeled element (section, equation, figure, etc.) without any surrounding text.

- **Literal:** `see equation \ref{eq:main}`
- **Inline:** $see equation \ref{eq:main}$
- **Block:**

  ```math
  see equation \ref{eq:main}
  ```

### `\rfloor`

Produces the right floor bracket delimiter (\u230b).

- **Literal:** `\lfloor x \rfloor`
- **Inline:** $\lfloor x \rfloor$
- **Block:**

  ```math
  \lfloor x \rfloor
  ```

### `\rgroup`

Produces the right group delimiter (a large right curved bracket used as a closing delimiter).

- **Literal:** `\lgroup x \rgroup`
- **Inline:** $\lgroup x \rgroup$
- **Block:**

  ```math
  \lgroup x \rgroup
  ```

### `\rho`

Produces the lowercase Greek letter rho (\u03c1).

- **Literal:** `\rho = 0.95`
- **Inline:** $\rho = 0.95$
- **Block:**

  ```math
  \rho = 0.95
  ```

### `\right`

Specifies a right (closing) delimiter that automatically scales to match the height of the enclosed formula. Must be paired with \left.

- **Literal:** `\left( \frac{a}{b} \right)`
- **Inline:** $\left( \frac{a}{b} \right)$
- **Block:**

  ```math
  \left( \frac{a}{b} \right)
  ```

### `\rightarrow`

Produces a right-pointing single-line arrow (\u2192).

- **Literal:** `f: A \rightarrow B`
- **Inline:** $f: A \rightarrow B$
- **Block:**

  ```math
  f: A \rightarrow B
  ```

### `\rightharpoondown`

Produces a right-pointing harpoon with the barb below the shaft (\u21c1).

- **Literal:** `x \rightharpoondown y`
- **Inline:** $x \rightharpoondown y$
- **Block:**

  ```math
  x \rightharpoondown y
  ```

### `\rightharpoonup`

Produces a right-pointing harpoon with the barb above the shaft (\u21c0).

- **Literal:** `x \rightharpoonup y`
- **Inline:** $x \rightharpoonup y$
- **Block:**

  ```math
  x \rightharpoonup y
  ```

### `\rlap`

Typesets the argument with zero width (right overlap), so subsequent content overlaps from the left edge of the argument.

- **Literal:** `\rlap{/}=`
- **Inline:** $\rlap{/}=$
- **Block:**

  ```math
  \rlap{/}=
  ```

### `\rm`

Switches to roman (upright) font style as a declaration affecting the current group.

- **Literal:** `{\rm AaBb12}`
- **Inline:** ${\rm AaBb12}$
- **Block:**

  ```math
  {\rm AaBb12}
  ```

### `\rmoustache`

Produces the right moustache delimiter (a bottom-right curved bracket, \u23b1) used as a closing delimiter.

- **Literal:** `\lmoustache x \rmoustache`
- **Inline:** $\lmoustache x \rmoustache$
- **Block:**

  ```math
  \lmoustache x \rmoustache
  ```

### `\root`

Produces a general nth root using the syntax \root n \of{x}. Unlike \sqrt with an optional argument, \root uses the plain TeX syntax with \of as a separator.

- **Literal:** `\root 3 \of{x+y}`
- **Inline:** $\root 3 \of{x+y}$
- **Block:**

  ```math
  \root 3 \of{x+y}
  ```

### `\rule`

Produces a solid filled rectangle (rule) of specified width and height. An optional vertical offset raises or lowers the rule relative to the baseline.

- **Literal:** `x\rule[2pt]{2em}{0.4pt}x`
- **Inline:** $x\rule[2pt]{2em}{0.4pt}x$
- **Block:**

  ```math
  x\rule[2pt]{2em}{0.4pt}x
  ```

### `\scriptscriptstyle`

Forces the scriptscript style (the smallest math style, used for second-level subscripts and superscripts). Overrides automatic style selection by TeX.

- **Literal:** `{\scriptscriptstyle \frac{a}{b}}`
- **Inline:** ${\scriptscriptstyle \frac{a}{b}}$
- **Block:**

  ```math
  {\scriptscriptstyle \frac{a}{b}}
  ```

### `\scriptsize`

Switches to a smaller font size corresponding to the size used for first-level subscripts and superscripts (approximately 7pt in a 10pt document).

- **Literal:** `{\scriptsize AB}`
- **Inline:** ${\scriptsize AB}$
- **Block:**

  ```math
  {\scriptsize AB}
  ```

### `\scriptstyle`

Forces the script style (the style automatically used for first-level subscripts and superscripts). Overrides automatic math style selection.

- **Literal:** `{\scriptstyle x+y}`
- **Inline:** ${\scriptstyle x+y}$
- **Block:**

  ```math
  {\scriptstyle x+y}
  ```

### `\searrow`

Produces a southeast-pointing diagonal arrow (down-right arrow, Unicode ↘).

- **Literal:** `A \searrow B`
- **Inline:** $A \searrow B$
- **Block:**

  ```math
  A \searrow B
  ```

### `\setminus`

Produces a reverse solidus (backslash) used as the set difference operator (Unicode ⧵). Denotes the set of elements in the left set that are not in the right set.

- **Literal:** `A \setminus B`
- **Inline:** $A \setminus B$
- **Block:**

  ```math
  A \setminus B
  ```

### `\sf`

Switches subsequent text to sans-serif font. An older-style font declaration that applies until the end of the current group.

- **Literal:** `{\sf Ab0}`
- **Inline:** ${\sf Ab0}$
- **Block:**

  ```math
  {\sf Ab0}
  ```

### `\sharp`

Produces the musical sharp symbol (Unicode ♯).

- **Literal:** `C\sharp`
- **Inline:** $C\sharp$
- **Block:**

  ```math
  C\sharp
  ```

### `\sigma`

Produces the lowercase Greek letter sigma (Unicode σ). Commonly used in mathematics to denote standard deviation, summation, or an algebraic map.

- **Literal:** `\sigma^2`
- **Inline:** $\sigma^2$
- **Block:**

  ```math
  \sigma^2
  ```

### `\sim`

Produces the tilde-like similarity relation symbol (Unicode ∼). Used in mathematics to denote similarity, proportionality, or asymptotic equivalence.

- **Literal:** `a \sim b`
- **Inline:** $a \sim b$
- **Block:**

  ```math
  a \sim b
  ```

### `\simeq`

Produces the 'similar or equal to' relation symbol (Unicode ≃). Combines the similarity tilde with an equality bar.

- **Literal:** `f(x) \simeq g(x)`
- **Inline:** $f(x) \simeq g(x)$
- **Block:**

  ```math
  f(x) \simeq g(x)
  ```

### `\skew`

Adjusts the horizontal position of an accent on a character by a specified amount. Used to fine-tune accent placement on letters where automatic centering is not ideal.

- **Literal:** `\skew{4}{\hat}{i}`
- **Inline:** $\skew{4}{\hat}{i}$
- **Block:**

  ```math
  \skew{4}{\hat}{i}
  ```

### `\small`

Switches to a slightly smaller font size (approximately 9pt in a 10pt document). A font-size declaration that applies until the end of the current group.

- **Literal:** `{\small small text}`
- **Inline:** ${\small small text}$
- **Block:**

  ```math
  {\small small text}
  ```

### `\smallint`

Produces a small integral sign that does not enlarge in display style (Unicode ∫, but rendered at text size). Unlike \int, it stays the same size regardless of math style.

- **Literal:** `\smallint_0^1 f(x)\,dx`
- **Inline:** $\smallint_0^1 f(x)\,dx$
- **Block:**

  ```math
  \smallint_0^1 f(x)\,dx
  ```

### `\smash`

Typesets its argument but pretends it has zero height and depth, preventing it from affecting vertical spacing. An optional argument 't' or 'b' suppresses only the height or depth respectively.

- **Literal:** `\sqrt{\smash[b]{y}}`
- **Inline:** $\sqrt{\smash[b]{y}}$
- **Block:**

  ```math
  \sqrt{\smash[b]{y}}
  ```

### `\smile`

Produces an upward-curving arc symbol (Unicode ⌣), resembling a smile. Used as a relation in mathematical typesetting.

- **Literal:** `a \smile b`
- **Inline:** $a \smile b$
- **Block:**

  ```math
  a \smile b
  ```

### `\space`

Produces a single space character. Equivalent to typing a space in the source, but explicit.

- **Literal:** `a\space b`
- **Inline:** $a\space b$
- **Block:**

  ```math
  a\space b
  ```

### `\spadesuit`

Produces the spade playing card suit symbol (Unicode ♠).

- **Literal:** `\spadesuit`
- **Inline:** $\spadesuit$
- **Block:**

  ```math
  \spadesuit
  ```

### `\sqcap`

Produces the square intersection symbol (Unicode ⊓), used as a binary operator analogous to set intersection but in contexts with a partial order.

- **Literal:** `A \sqcap B`
- **Inline:** $A \sqcap B$
- **Block:**

  ```math
  A \sqcap B
  ```

### `\sqcup`

Produces the square union symbol (Unicode ⊔), used as a binary operator analogous to set union but in contexts with a partial order or join operation.

- **Literal:** `A \sqcup B`
- **Inline:** $A \sqcup B$
- **Block:**

  ```math
  A \sqcup B
  ```

### `\sqrt`

Produces a square root radical over its argument. An optional argument specifies the root index for nth roots (e.g., cube root, fourth root).

- **Literal:** `\sqrt[3]{x+y}`
- **Inline:** $\sqrt[3]{x+y}$
- **Block:**

  ```math
  \sqrt[3]{x+y}
  ```

### `\sqsubseteq`

Produces the square subset-or-equal symbol (Unicode ⊑), used in lattice theory and order theory to denote the 'below or equal' relation.

- **Literal:** `A \sqsubseteq B`
- **Inline:** $A \sqsubseteq B$
- **Block:**

  ```math
  A \sqsubseteq B
  ```

### `\sqsupseteq`

Produces the square superset-or-equal symbol (Unicode ⊒), the converse of \sqsubseteq.

- **Literal:** `B \sqsupseteq A`
- **Inline:** $B \sqsupseteq A$
- **Block:**

  ```math
  B \sqsupseteq A
  ```

### `\stackbin`

Places one expression above a binary operator. Typesets the second argument as a binary operator with the first argument stacked on top using \limits.

- **Literal:** `\stackbin{\text{def}}{+}`
- **Inline:** $\stackbin{\text{def}}{+}$
- **Block:**

  ```math
  \stackbin{\text{def}}{+}
  ```

### `\stackrel`

Places one expression above a relation symbol. The first argument appears in script size above the second argument, which is treated as a relation.

- **Literal:** `\stackrel{!}{=}`
- **Inline:** $\stackrel{!}{=}$
- **Block:**

  ```math
  \stackrel{!}{=}
  ```

### `\star`

Produces a five-pointed star symbol (Unicode ⋆) used as a binary operator, often for convolution, cross-correlation, or abstract binary operations.

- **Literal:** `f \star g`
- **Inline:** $f \star g$
- **Block:**

  ```math
  f \star g
  ```

### `\strut`

Inserts an invisible strut of fixed height (8.6pt) and depth (3pt) with zero width. Used to ensure consistent vertical spacing in rows where some entries might otherwise be too short.

- **Literal:** `\frac{\strut a}{\strut b}`
- **Inline:** $\frac{\strut a}{\strut b}$
- **Block:**

  ```math
  \frac{\strut a}{\strut b}
  ```

### `\subset`

Produces the proper subset symbol (Unicode ⊂). Denotes that the left set is contained in the right set (and may or may not be equal to it, depending on convention).

- **Literal:** `A \subset B`
- **Inline:** $A \subset B$
- **Block:**

  ```math
  A \subset B
  ```

### `\subseteq`

Produces the subset-or-equal symbol (Unicode ⊆). Denotes that the left set is a subset of or equal to the right set.

- **Literal:** `A \subseteq B`
- **Inline:** $A \subseteq B$
- **Block:**

  ```math
  A \subseteq B
  ```

### `\succ`

Produces the 'succeeds' or 'comes after' relation symbol (Unicode ≻), the converse of \prec.

- **Literal:** `b \succ a`
- **Inline:** $b \succ a$
- **Block:**

  ```math
  b \succ a
  ```

### `\succeq`

Produces the 'succeeds or equal to' relation symbol (Unicode ⪰), combining the succeeds relation with equality.

- **Literal:** `b \succeq a`
- **Inline:** $b \succeq a$
- **Block:**

  ```math
  b \succeq a
  ```

### `\sum`

Produces the summation operator (Unicode ∑). In display style the limits appear above and below; in text style they appear as subscripts and superscripts.

- **Literal:** `\sum_{i=1}^{n} i^2`
- **Inline:** $\sum_{i=1}^{n} i^2$
- **Block:**

  ```math
  \sum_{i=1}^{n} i^2
  ```

### `\sup`

Produces the supremum operator 'sup' in upright roman font, with proper math operator spacing.

- **Literal:** `\sup_{x \in S} f(x)`
- **Inline:** $\sup_{x \in S} f(x)$
- **Block:**

  ```math
  \sup_{x \in S} f(x)
  ```

### `\supset`

Produces the proper superset symbol (Unicode ⊃). Denotes that the left set contains the right set.

- **Literal:** `B \supset A`
- **Inline:** $B \supset A$
- **Block:**

  ```math
  B \supset A
  ```

### `\supseteq`

Produces the superset-or-equal symbol (Unicode ⊇). Denotes that the left set contains or equals the right set.

- **Literal:** `B \supseteq A`
- **Inline:** $B \supseteq A$
- **Block:**

  ```math
  B \supseteq A
  ```

### `\surd`

Produces the radical symbol alone (Unicode √), without a vinculum (overline bar). Unlike \sqrt, it does not take an argument.

- **Literal:** `\surd`
- **Inline:** $\surd$
- **Block:**

  ```math
  \surd
  ```

### `\swarrow`

Produces a southwest-pointing diagonal arrow (down-left arrow, Unicode ↙).

- **Literal:** `A \swarrow B`
- **Inline:** $A \swarrow B$
- **Block:**

  ```math
  A \swarrow B
  ```

### `\symbb`

Applies the double-struck (blackboard bold) font variant to its argument. Equivalent to \mathbb but using the unicode-math style naming convention.

- **Literal:** `\symbb{R}`
- **Inline:** $\symbb{R}$
- **Block:**

  ```math
  \symbb{R}
  ```

### `\symbf`

Applies the bold (and bold-italic for letters) font variant to its argument. Equivalent to \mathbf but using the unicode-math style naming convention.

- **Literal:** `\symbf{x}`
- **Inline:** $\symbf{x}$
- **Block:**

  ```math
  \symbf{x}
  ```

### `\symbfcal`

Applies the bold calligraphic font variant to its argument. Combines the calligraphic script style with bold weight.

- **Literal:** `\symbfcal{A}`
- **Inline:** $\symbfcal{A}$
- **Block:**

  ```math
  \symbfcal{A}
  ```

### `\symbffrak`

Applies the bold fraktur (blackletter) font variant to its argument. Combines the fraktur style with bold weight.

- **Literal:** `\symbffrak{g}`
- **Inline:** $\symbffrak{g}$
- **Block:**

  ```math
  \symbffrak{g}
  ```

### `\symbfit`

Applies bold italic math font variant to its argument. From the unicode-math package: selects the bold italic symbol alphabet.

- **Literal:** `\symbfit{x}`
- **Inline:** $\symbfit{x}$
- **Block:**

  ```math
  \symbfit{x}
  ```

### `\symbfscr`

Applies bold script math font variant to its argument. From the unicode-math package: selects the bold script symbol alphabet.

- **Literal:** `\symbfscr{A}`
- **Inline:** $\symbfscr{A}$
- **Block:**

  ```math
  \symbfscr{A}
  ```

### `\symbfsf`

Applies bold sans-serif math font variant to its argument. From the unicode-math package: selects the bold sans-serif symbol alphabet.

- **Literal:** `\symbfsf{g}`
- **Inline:** $\symbfsf{g}$
- **Block:**

  ```math
  \symbfsf{g}
  ```

### `\symbfsfit`

Applies bold sans-serif italic math font variant to its argument. From the unicode-math package: selects the bold sans-serif italic symbol alphabet.

- **Literal:** `\symbfsfit{x}`
- **Inline:** $\symbfsfit{x}$
- **Block:**

  ```math
  \symbfsfit{x}
  ```

### `\symbfsfup`

Applies bold sans-serif upright math font variant to its argument. From the unicode-math package: selects the bold sans-serif upright symbol alphabet.

- **Literal:** `\symbfsfup{x}`
- **Inline:** $\symbfsfup{x}$
- **Block:**

  ```math
  \symbfsfup{x}
  ```

### `\symbfup`

Applies bold upright math font variant to its argument. From the unicode-math package: selects the bold upright symbol alphabet.

- **Literal:** `\symbfup{x}`
- **Inline:** $\symbfup{x}$
- **Block:**

  ```math
  \symbfup{x}
  ```

### `\symcal`

Applies calligraphic math font variant to its argument. From the unicode-math package: selects the calligraphic symbol alphabet. Equivalent to \mathcal for backwards compatibility.

- **Literal:** `\symcal{G}`
- **Inline:** $\symcal{G}$
- **Block:**

  ```math
  \symcal{G}
  ```

### `\symfrak`

Applies Fraktur (blackletter) math font variant to its argument. From the unicode-math package: selects the Fraktur symbol alphabet. Equivalent to \mathfrak for backwards compatibility.

- **Literal:** `\symfrak{G}`
- **Inline:** $\symfrak{G}$
- **Block:**

  ```math
  \symfrak{G}
  ```

### `\symit`

Applies italic math font variant to its argument. From the unicode-math package: selects the italic symbol alphabet.

- **Literal:** `\symit{x}`
- **Inline:** $\symit{x}$
- **Block:**

  ```math
  \symit{x}
  ```

### `\symnormal`

Applies the default (normal, unstyled) math font variant to its argument. From the unicode-math package: resets to the default symbol alphabet.

- **Literal:** `\symnormal{x}`
- **Inline:** $\symnormal{x}$
- **Block:**

  ```math
  \symnormal{x}
  ```

### `\symrm`

Applies roman (upright) math font variant to its argument. From the unicode-math package: selects the roman symbol alphabet.

- **Literal:** `\symrm{x}`
- **Inline:** $\symrm{x}$
- **Block:**

  ```math
  \symrm{x}
  ```

### `\symscr`

Applies script math font variant to its argument. From the unicode-math package: selects the script symbol alphabet.

- **Literal:** `\symscr{A}`
- **Inline:** $\symscr{A}$
- **Block:**

  ```math
  \symscr{A}
  ```

### `\symsf`

Applies sans-serif math font variant to its argument. From the unicode-math package: selects the sans-serif symbol alphabet (with fallback to sans-serif italic).

- **Literal:** `\symsf{x}`
- **Inline:** $\symsf{x}$
- **Block:**

  ```math
  \symsf{x}
  ```

### `\symsfit`

Applies sans-serif italic math font variant to its argument. From the unicode-math package: selects the sans-serif italic symbol alphabet.

- **Literal:** `\symsfit{x}`
- **Inline:** $\symsfit{x}$
- **Block:**

  ```math
  \symsfit{x}
  ```

### `\symsfup`

Applies sans-serif upright math font variant to its argument. From the unicode-math package: selects the sans-serif upright symbol alphabet.

- **Literal:** `\symsfup{x}`
- **Inline:** $\symsfup{x}$
- **Block:**

  ```math
  \symsfup{x}
  ```

### `\symtt`

Applies typewriter (monospace) math font variant to its argument. From the unicode-math package: selects the typewriter symbol alphabet.

- **Literal:** `\symtt{x}`
- **Inline:** $\symtt{x}$
- **Block:**

  ```math
  \symtt{x}
  ```

### `\symup`

Applies upright math font variant to its argument. From the unicode-math package: selects the upright symbol alphabet.

- **Literal:** `\symup{x}`
- **Inline:** $\symup{x}$
- **Block:**

  ```math
  \symup{x}
  ```

### `\tau`

Produces the lowercase Greek letter tau (τ).

- **Literal:** `\tau`
- **Inline:** $\tau$
- **Block:**

  ```math
  \tau
  ```

### `\text`

Renders its argument as text within math mode. Accepts nested $...$ fragments for inline math within the text.

- **Literal:** `\text{if } b`
- **Inline:** $\text{if } b$
- **Block:**

  ```math
  \text{if } b
  ```

### `\textbf`

Renders its argument in bold text font.

- **Literal:** `\textbf{Ab0}`
- **Inline:** $\textbf{Ab0}$
- **Block:**

  ```math
  \textbf{Ab0}
  ```

### `\textit`

Renders its argument in italic text font.

- **Literal:** `\textit{Ab0}`
- **Inline:** $\textit{Ab0}$
- **Block:**

  ```math
  \textit{Ab0}
  ```

### `\textnormal`

Renders its argument in the main document (normal/upright) text font. Returns text to the base document font style.

- **Literal:** `\textnormal{Ab0}`
- **Inline:** $\textnormal{Ab0}$
- **Block:**

  ```math
  \textnormal{Ab0}
  ```

### `\textrm`

Renders its argument in roman (serif) text font.

- **Literal:** `\textrm{Ab0}`
- **Inline:** $\textrm{Ab0}$
- **Block:**

  ```math
  \textrm{Ab0}
  ```

### `\textsf`

Renders its argument in sans-serif text font.

- **Literal:** `\textsf{Ab0}`
- **Inline:** $\textsf{Ab0}$
- **Block:**

  ```math
  \textsf{Ab0}
  ```

### `\textstyle`

Switches to text style for mathematical content. Overrides automatic style selection so that math is typeset in text-style (as if in inline math mode).

- **Literal:** `\textstyle\sum_{i=1}^n`
- **Inline:** $\textstyle\sum_{i=1}^n$
- **Block:**

  ```math
  \textstyle\sum_{i=1}^n
  ```

### `\texttt`

Renders its argument in typewriter (monospace) text font.

- **Literal:** `\texttt{Ab0}`
- **Inline:** $\texttt{Ab0}$
- **Block:**

  ```math
  \texttt{Ab0}
  ```

### `\textup`

Renders its argument in upright (non-italic) text font.

- **Literal:** `\textup{Ab0}`
- **Inline:** $\textup{Ab0}$
- **Block:**

  ```math
  \textup{Ab0}
  ```

### `\theta`

Produces the lowercase Greek letter theta (θ).

- **Literal:** `\theta`
- **Inline:** $\theta$
- **Block:**

  ```math
  \theta
  ```

### `\thinspace`

Produces a thin space (3/18 em). Used to add a small horizontal gap between elements.

- **Literal:** `a\thinspace b`
- **Inline:** $a\thinspace b$
- **Block:**

  ```math
  a\thinspace b
  ```

### `\tilde`

Places a tilde accent (~) above its argument.

- **Literal:** `\tilde{a}`
- **Inline:** $\tilde{a}$
- **Block:**

  ```math
  \tilde{a}
  ```

### `\times`

Produces the multiplication sign (x), used as a binary operator.

- **Literal:** `a \times b`
- **Inline:** $a \times b$
- **Block:**

  ```math
  a \times b
  ```

### `\tiny`

Switches to tiny font size, affecting all subsequent math in the current group.

- **Literal:** `\tiny AB`
- **Inline:** $\tiny AB$
- **Block:**

  ```math
  \tiny AB
  ```

### `\to`

Produces a right arrow (->), equivalent to \rightarrow. Used to denote functions, limits, or implications.

- **Literal:** `a \to b`
- **Inline:** $a \to b$
- **Block:**

  ```math
  a \to b
  ```

### `\top`

Produces the top symbol (T), representing logical truth or the greatest element in a lattice.

- **Literal:** `\top`
- **Inline:** $\top$
- **Block:**

  ```math
  \top
  ```

### `\triangle`

Produces an upward-pointing triangle symbol (triangle).

- **Literal:** `\triangle`
- **Inline:** $\triangle$
- **Block:**

  ```math
  \triangle
  ```

### `\triangleleft`

Produces a left-pointing triangle (triangleleft) used as a binary operator.

- **Literal:** `a \triangleleft b`
- **Inline:** $a \triangleleft b$
- **Block:**

  ```math
  a \triangleleft b
  ```

### `\triangleright`

Produces a right-pointing triangle (triangleright) used as a binary operator.

- **Literal:** `a \triangleright b`
- **Inline:** $a \triangleright b$
- **Block:**

  ```math
  a \triangleright b
  ```

### `\tt`

Switches to typewriter (monospace) font. A declaration form that affects all subsequent content in the current group.

- **Literal:** `{\tt Ab0}`
- **Inline:** ${\tt Ab0}$
- **Block:**

  ```math
  {\tt Ab0}
  ```

### `\underbrace`

Places a brace beneath its argument, with an optional annotation below the brace.

- **Literal:** `\underbrace{a+b+c}_{\text{note}}`
- **Inline:** $\underbrace{a+b+c}_{\text{note}}$
- **Block:**

  ```math
  \underbrace{a+b+c}_{\text{note}}
  ```

### `\underleftarrow`

Places a left-pointing arrow beneath its argument.

- **Literal:** `\underleftarrow{AB}`
- **Inline:** $\underleftarrow{AB}$
- **Block:**

  ```math
  \underleftarrow{AB}
  ```

### `\underleftrightarrow`

Places a left-right arrow beneath its argument.

- **Literal:** `\underleftrightarrow{AB}`
- **Inline:** $\underleftrightarrow{AB}$
- **Block:**

  ```math
  \underleftrightarrow{AB}
  ```

### `\underline`

Places a horizontal line beneath its argument.

- **Literal:** `\underline{AB}`
- **Inline:** $\underline{AB}$
- **Block:**

  ```math
  \underline{AB}
  ```

### `\underparen`

Places a parenthesis arc beneath its argument.

- **Literal:** `\underparen{AB}`
- **Inline:** $\underparen{AB}$
- **Block:**

  ```math
  \underparen{AB}
  ```

### `\underrightarrow`

Places a right-pointing arrow underneath the argument.

- **Literal:** `\underrightarrow{AB}`
- **Inline:** $\underrightarrow{AB}$
- **Block:**

  ```math
  \underrightarrow{AB}
  ```

### `\underset`

Places the first argument (in scriptstyle) below the second argument, with the second argument on the baseline.

- **Literal:** `\underset{!}{=}`
- **Inline:** $\underset{!}{=}$
- **Block:**

  ```math
  \underset{!}{=}
  ```

### `\uparrow`

Produces a single-line upward-pointing arrow symbol (↑).

- **Literal:** `\uparrow`
- **Inline:** $\uparrow$
- **Block:**

  ```math
  \uparrow
  ```

### `\updownarrow`

Produces a single-line bidirectional vertical arrow (↕).

- **Literal:** `\updownarrow`
- **Inline:** $\updownarrow$
- **Block:**

  ```math
  \updownarrow
  ```

### `\uplus`

Produces the multiset union binary operator symbol (⊎), a union symbol with a plus sign inside.

- **Literal:** `A \uplus B`
- **Inline:** $A \uplus B$
- **Block:**

  ```math
  A \uplus B
  ```

### `\uproot`

Adjusts the vertical position of the index (root exponent) inside \sqrt or \root. A positive integer moves the index up; a negative integer moves it down.

- **Literal:** `\sqrt[\uproot{2} 3]{x}`
- **Inline:** $\sqrt[\uproot{2} 3]{x}$
- **Block:**

  ```math
  \sqrt[\uproot{2} 3]{x}
  ```

### `\upsilon`

Produces the lowercase Greek letter upsilon (υ).

- **Literal:** `\upsilon`
- **Inline:** $\upsilon$
- **Block:**

  ```math
  \upsilon
  ```

### `\varepsilon`

Produces the variant (cursive) epsilon symbol (ε), as opposed to the straight-form \epsilon.

- **Literal:** `\varepsilon > 0`
- **Inline:** $\varepsilon > 0$
- **Block:**

  ```math
  \varepsilon > 0
  ```

### `\varphi`

Produces the variant phi symbol (φ), the cursive/script form as opposed to \phi.

- **Literal:** `\varphi(x)`
- **Inline:** $\varphi(x)$
- **Block:**

  ```math
  \varphi(x)
  ```

### `\varpi`

Produces the variant pi symbol (ϖ), the script/closed-loop form as opposed to \pi.

- **Literal:** `\varpi`
- **Inline:** $\varpi$
- **Block:**

  ```math
  \varpi
  ```

### `\varrho`

Produces the variant rho symbol (ϱ), a rounder form without a descender, as opposed to \rho.

- **Literal:** `\varrho`
- **Inline:** $\varrho$
- **Block:**

  ```math
  \varrho
  ```

### `\varsigma`

Produces the variant sigma symbol (ς), the final/terminal form used at the end of Greek words.

- **Literal:** `\varsigma`
- **Inline:** $\varsigma$
- **Block:**

  ```math
  \varsigma
  ```

### `\vartheta`

Produces the variant theta symbol (ϑ), a script form as opposed to the standard \theta.

- **Literal:** `\vartheta`
- **Inline:** $\vartheta$
- **Block:**

  ```math
  \vartheta
  ```

### `\vbox`

Creates a vertical box whose baseline is the baseline of its bottom-most element. The content is typeset in a paragraph-like mode.

- **Literal:** `\vbox{\hsize=10em a + b + c}`
- **Inline:** $\vbox{\hsize=10em a + b + c}$
- **Block:**

  ```math
  \vbox{\hsize=10em a + b + c}
  ```

### `\vcenter`

Creates a vertical box centered on the math axis (approximately the height of a minus sign). Only valid in math mode.

- **Literal:** `\vcenter{\hbox{$\frac{a}{b}$}}`
- **Inline:** $\vcenter{\hbox{$\frac{a}{b}$}}$
- **Block:**

  ```math
  \vcenter{\hbox{$\frac{a}{b}$}}
  ```

### `\vdash`

Produces the provability/turnstile relation symbol (⊢), a vertical bar with a horizontal dash.

- **Literal:** `\Gamma \vdash A`
- **Inline:** $\Gamma \vdash A$
- **Block:**

  ```math
  \Gamma \vdash A
  ```

### `\vdots`

Produces vertical ellipsis (⋮), three dots arranged vertically.

- **Literal:** `\begin{pmatrix} a \\ \vdots \\ z \end{pmatrix}`
- **Inline:** $\begin{pmatrix} a \\ \vdots \\ z \end{pmatrix}$
- **Block:**

  ```math
  \begin{pmatrix} a \\ \vdots \\ z \end{pmatrix}
  ```

### `\vec`

Places a right-pointing arrow accent over the argument to denote a vector.

- **Literal:** `\vec{F} = m\vec{a}`
- **Inline:** $\vec{F} = m\vec{a}$
- **Block:**

  ```math
  \vec{F} = m\vec{a}
  ```

### `\vee`

Produces the logical disjunction (OR) binary operator symbol (∨), a downward-pointing v shape.

- **Literal:** `A \vee B`
- **Inline:** $A \vee B$
- **Block:**

  ```math
  A \vee B
  ```

### `\vert`

Produces a single vertical bar (|) used as a delimiter, typically for absolute values.

- **Literal:** `\vert x \vert`
- **Inline:** $\vert x \vert$
- **Block:**

  ```math
  \vert x \vert
  ```

### `\vphantom`

Creates an invisible strut with the same height and depth as the argument but zero width, reserving vertical space without occupying horizontal space.

- **Literal:** `\sum_{\vphantom{X}i=1}^{n}`
- **Inline:** $\sum_{\vphantom{X}i=1}^{n}$
- **Block:**

  ```math
  \sum_{\vphantom{X}i=1}^{n}
  ```

### `\vtop`

Creates a vertical box whose baseline is the baseline of its topmost element (opposite of \vbox).

- **Literal:** `\vtop{\hsize=10em a + b + c}`
- **Inline:** $\vtop{\hsize=10em a + b + c}$
- **Block:**

  ```math
  \vtop{\hsize=10em a + b + c}
  ```

### `\wedge`

Produces the logical conjunction (AND) binary operator symbol (∧).

- **Literal:** `A \wedge B`
- **Inline:** $A \wedge B$
- **Block:**

  ```math
  A \wedge B
  ```

### `\widehat`

Places a wide circumflex (hat) accent over the argument, scaling to cover multiple characters.

- **Literal:** `\widehat{ABC}`
- **Inline:** $\widehat{ABC}$
- **Block:**

  ```math
  \widehat{ABC}
  ```

### `\widetilde`

Places a wide tilde accent over the argument, scaling to cover multiple characters.

- **Literal:** `\widetilde{ABC}`
- **Inline:** $\widetilde{ABC}$
- **Block:**

  ```math
  \widetilde{ABC}
  ```

### `\wp`

Produces the Weierstrass elliptic function symbol (℘).

- **Literal:** `\wp(z)`
- **Inline:** $\wp(z)$
- **Block:**

  ```math
  \wp(z)
  ```

### `\wr`

Produces the wreath product binary operator symbol (≀).

- **Literal:** `G \wr H`
- **Inline:** $G \wr H$
- **Block:**

  ```math
  G \wr H
  ```

### `\xi`

Produces the lowercase Greek letter xi (ξ).

- **Literal:** `\xi`
- **Inline:** $\xi$
- **Block:**

  ```math
  \xi
  ```

### `\zeta`

Produces the lowercase Greek letter zeta (ζ).

- **Literal:** `\zeta(s)`
- **Inline:** $\zeta(s)$
- **Block:**

  ```math
  \zeta(s)
  ```

### `\{`

Literal left brace delimiter. Non-stretchy when used alone.

- **Literal:** `\{1,2,3\}`
- **Inline:** $\{1,2,3\}$
- **Block:**

  ```math
  \{1,2,3\}
  ```

### `\}`

Literal right brace delimiter. Non-stretchy when used alone.

- **Literal:** `\{1,2,3\}`
- **Inline:** $\{1,2,3\}$
- **Block:**

  ```math
  \{1,2,3\}
  ```

### `^`

Superscript operator. Typesets the following token or group as a superscript.

*Reserved LaTeX character.*

- **Literal:** `x^2`
- **Inline:** $x^2$
- **Block:**

  ```math
  x^2
  ```

### `_`

Subscript operator. Typesets the following token or group as a subscript.

- **Literal:** `x_i`
- **Inline:** $x_i$
- **Block:**

  ```math
  x_i
  ```

### `array`

Creates a mathematical array (table) with specified column alignment. Can only be used in math mode. Columns are separated by & and rows by \\.

- **Literal:** `\begin{array}{ccc} a & b & c \\ d & e & f \end{array}`
- **Inline:** $\begin{array}{ccc} a & b & c \\ d & e & f \end{array}$
- **Block:**

  ```math
  \begin{array}{ccc} a & b & c \\ d & e & f \end{array}
  ```

### `darray`

Like the array environment but forces display style for all entries.

- **Literal:** `\begin{darray}{cc} a & b \\ c & d \end{darray}`
- **Inline:** $\begin{darray}{cc} a & b \\ c & d \end{darray}$
- **Block:**

  ```math
  \begin{darray}{cc} a & b \\ c & d \end{darray}
  ```

### `displaymath`

Typesets mathematical content on its own centered line in display style, without an equation number.

- **Literal:** `\begin{displaymath} E = mc^2 \end{displaymath}`
- **Inline:** $\begin{displaymath} E = mc^2 \end{displaymath}$
- **Block:**

  ```math
  \begin{displaymath} E = mc^2 \end{displaymath}
  ```

### `eqnarray`

Displays a sequence of equations or inequalities in a three-column layout aligned at & markers, with optional automatic line numbering.

- **Literal:** `\begin{eqnarray} a &=& b + c \\ d &=& e + f \end{eqnarray}`
- **Inline:** $\begin{eqnarray} a &=& b + c \\ d &=& e + f \end{eqnarray}$
- **Block:**

  ```math
  \begin{eqnarray} a &=& b + c \\ d &=& e + f \end{eqnarray}
  ```

### `equation`

Typesets a single centered equation in display style with an automatic equation number.

- **Literal:** `\begin{equation} E = mc^2 \end{equation}`
- **Inline:** $\begin{equation} E = mc^2 \end{equation}$
- **Block:**

  ```math
  \begin{equation} E = mc^2 \end{equation}
  ```

### `indentalign`

Controls indentation and horizontal alignment of wrapped lines when automatic line-breaking is enabled. The required argument specifies alignment (l/c/r) for first, middle, and last lines.

- **Literal:** `\begin{indentalign}[0em][1em]{l} x = A + B + C \\ + D + E \end{indentalign}`
- **Inline:** $\begin{indentalign}[0em][1em]{l} x = A + B + C \\ + D + E \end{indentalign}$
- **Block:**

  ```math
  \begin{indentalign}[0em][1em]{l} x = A + B + C \\ + D + E \end{indentalign}
  ```

### `math`

Inserts inline mathematical content within running text.

- **Literal:** `\begin{math} a + b \end{math}`
- **Inline:** $\begin{math} a + b \end{math}$
- **Block:**

  ```math
  \begin{math} a + b \end{math}
  ```

### `{`

Begins a group or required argument. Used to delimit groups of tokens.

*Reserved LaTeX character.*

- **Literal:** `{a+b}`
- **Inline:** ${a+b}$
- **Block:**

  ```math
  {a+b}
  ```

### `}`

Ends a group or required argument.

*Reserved LaTeX character.*

- **Literal:** `{a+b}`
- **Inline:** ${a+b}$
- **Block:**

  ```math
  {a+b}
  ```

### `~`

Non-breaking interword space (tie). Prevents a line break at this position.

*Reserved LaTeX character.*

- **Literal:** `Dr.~Smith`
- **Inline:** $Dr.~Smith$
- **Block:**

  ```math
  Dr.~Smith
  ```

## bbox

### `\bbox`

Places a bounding box (colored background, border, or padding) around a math expression.

- **Literal:** `\bbox[red, 2pt]{x + y}`
- **Inline:** $\bbox[red, 2pt]{x + y}$
- **Block:**

  ```math
  \bbox[red, 2pt]{x + y}
  ```

## boldsymbol

### `\boldsymbol`

Renders its argument in bold mathematical font. Works for symbols, Greek letters, and operators, unlike \mathbf which is limited to Roman letters.

- **Literal:** `\boldsymbol{\alpha + \beta}`
- **Inline:** $\boldsymbol{\alpha + \beta}$
- **Block:**

  ```math
  \boldsymbol{\alpha + \beta}
  ```

## dsfont

### `\mathds`

Typesets characters using the dsfont double-struck (doublestroke) font. Covers all Roman capital letters, '1', 'h', and 'k'.

- **Literal:** `\mathds{N} \subset \mathds{Z} \subset \mathds{R}`
- **Inline:** $\mathds{N} \subset \mathds{Z} \subset \mathds{R}$
- **Block:**

  ```math
  \mathds{N} \subset \mathds{Z} \subset \mathds{R}
  ```

## enclose

### `\enclose`

Encloses math content with one or more MathML menclose notations such as circles, boxes, strikethroughs, or other marks.

- **Literal:** `\enclose{circle}[mathcolor=red]{x}`
- **Inline:** $\enclose{circle}[mathcolor=red]{x}$
- **Block:**

  ```math
  \enclose{circle}[mathcolor=red]{x}
  ```

## require

### `\require`

Loads a MathJax extension on demand. Takes the extension name as argument, enabling commands from that extension within the current expression.

- **Literal:** `\require{cancel}\cancel{x+1}`
- **Inline:** $\require{cancel}\cancel{x+1}$
- **Block:**

  ```math
  \require{cancel}\cancel{x+1}
  ```

## setoptions

### `\setOptions`

Changes MathJax configuration options for the TeX input jax or a specific package from within a TeX expression. Changes are global and affect all subsequent expressions.

- **Literal:** `\setOptions{tagSide=left}`
- **Inline:** $\setOptions{tagSide=left}$
- **Block:**

  ```math
  \setOptions{tagSide=left}
  ```

## texhtml

### `<`

Triggers parsing of HTML tags within TeX expressions. Used to start <tex-html>...</tex-html> blocks that embed raw HTML in math.

- **Literal:** `x = <tex-html><input type="text" size="5"/></tex-html>`
- **Inline:** $x = <tex-html><input type="text" size="5"/></tex-html>$
- **Block:**

  ```math
  x = <tex-html><input type="text" size="5"/></tex-html>
  ```

## verb

### `\verb`

Typesets its argument verbatim in a monospaced (typewriter) font, without interpreting backslash commands or special characters.

- **Literal:** `\verb!\frac a b!`
- **Inline:** $\verb!\frac a b!$
- **Block:**

  ```math
  \verb!\frac a b!
  ```

## centernot

### `\centerOver`

Overlays a second symbol centered on top of a first symbol. The result takes the width and TeX class of the first symbol.

- **Literal:** `\centerOver{\bigcirc}{\small\triangle}`
- **Inline:** $\centerOver{\bigcirc}{\small\triangle}$
- **Block:**

  ```math
  \centerOver{\bigcirc}{\small\triangle}
  ```

### `\centernot`

Negates a following operator or relation with a slash that is centered on it, providing better alignment than the standard \not command.

- **Literal:** `A \centernot\longrightarrow B`
- **Inline:** $A \centernot\longrightarrow B$
- **Block:**

  ```math
  A \centernot\longrightarrow B
  ```

## unicode

### `\U`

Takes a hexadecimal Unicode code point and reinjects the corresponding character back into the TeX input string for further processing by the TeX interpreter.

- **Literal:** `\U{5C}sum`
- **Inline:** $\U{5C}sum$
- **Block:**

  ```math
  \U{5C}sum
  ```

### `\unicode`

Inserts a Unicode character specified by a decimal or hexadecimal code point, with optional control over character height, depth, and font.

- **Literal:** `\unicode{x41}`
- **Inline:** $\unicode{x41}$
- **Block:**

  ```math
  \unicode{x41}
  ```

## action

### `\mathtip`

Displays math content with a tooltip that shows additional math when hovered or clicked.

- **Literal:** `\mathtip{x}{x = 2}`
- **Inline:** $\mathtip{x}{x = 2}$
- **Block:**

  ```math
  \mathtip{x}{x = 2}
  ```

### `\texttip`

Displays math content with a plain-text tooltip when hovered or clicked.

- **Literal:** `\texttip{F}{force}`
- **Inline:** $\texttip{F}{force}$
- **Block:**

  ```math
  \texttip{F}{force}
  ```

### `\toggle`

Displays the first math expression and cycles through subsequent ones when clicked. Terminated by \endtoggle.

- **Literal:** `\toggle{(x+1)^2}{x^2 + 2x + 1}\endtoggle`
- **Inline:** $\toggle{(x+1)^2}{x^2 + 2x + 1}\endtoggle$
- **Block:**

  ```math
  \toggle{(x+1)^2}{x^2 + 2x + 1}\endtoggle
  ```

## cases

### `&`

Alignment tab character used within array-like environments (including numcases and subnumcases) to separate columns or align elements.

- **Literal:** `\begin{numcases}{|x|=} x, & x \geq 0 \\ -x, & x < 0 \end{numcases}`
- **Inline:** $\begin{numcases}{|x|=} x, & x \geq 0 \\ -x, & x < 0 \end{numcases}$
- **Block:**

  ```math
  \begin{numcases}{|x|=} x, & x \geq 0 \\ -x, & x < 0 \end{numcases}
  ```

### `numcases`

Environment that produces multi-case equations where each case is given a separate equation number. Takes the left-hand side expression as a mandatory argument.

- **Literal:** `\begin{numcases}{|x|=} x, & x \geq 0 \\ -x, & x < 0 \end{numcases}`
- **Inline:** $\begin{numcases}{|x|=} x, & x \geq 0 \\ -x, & x < 0 \end{numcases}$
- **Block:**

  ```math
  \begin{numcases}{|x|=} x, & x \geq 0 \\ -x, & x < 0 \end{numcases}
  ```

### `subnumcases`

Environment similar to numcases but numbers each case with the overall equation number plus a letter (e.g., 8a, 8b, ...).

- **Literal:** `\begin{subnumcases}{f(x)=} x, & x \geq 0 \\ -x, & x < 0 \end{subnumcases}`
- **Inline:** $\begin{subnumcases}{f(x)=} x, & x \geq 0 \\ -x, & x < 0 \end{subnumcases}$
- **Block:**

  ```math
  \begin{subnumcases}{f(x)=} x, & x \geq 0 \\ -x, & x < 0 \end{subnumcases}
  ```

## colortbl

### `\cellcolor`

Colors a single table cell. Can be placed anywhere within the target cell.

- **Literal:** `\begin{array}{|c|c|} \cellcolor{yellow} a & b \end{array}`
- **Inline:** $\begin{array}{|c|c|} \cellcolor{yellow} a & b \end{array}$
- **Block:**

  ```math
  \begin{array}{|c|c|} \cellcolor{yellow} a & b \end{array}
  ```

### `\columncolor`

Colors a table column. Can be used in the table preamble or in the first cell of the column.

- **Literal:** `\begin{array}{>\columncolor{blue}c c} a & b \end{array}`
- **Inline:** $\begin{array}{>\columncolor{blue}c c} a & b \end{array}$
- **Block:**

  ```math
  \begin{array}{>\columncolor{blue}c c} a & b \end{array}
  ```

### `\rowcolor`

Colors a single table row. Must be used in the first cell of the row.

- **Literal:** `\begin{array}{|c|c|} \rowcolor{cyan} a & b \end{array}`
- **Inline:** $\begin{array}{|c|c|} \rowcolor{cyan} a & b \end{array}$
- **Block:**

  ```math
  \begin{array}{|c|c|} \rowcolor{cyan} a & b \end{array}
  ```

## units

### `\nicefrac`

Produces a beveled (diagonal) fraction, rendering numerator and denominator with a slanted fraction bar.

- **Literal:** `\nicefrac{1}{2}`
- **Inline:** $\nicefrac{1}{2}$
- **Block:**

  ```math
  \nicefrac{1}{2}
  ```

### `\unitfrac`

Typesets a fractional unit expression (numerator/denominator) in roman font, optionally preceded by a value.

- **Literal:** `\unitfrac[9.8]{m}{s^2}`
- **Inline:** $\unitfrac[9.8]{m}{s^2}$
- **Block:**

  ```math
  \unitfrac[9.8]{m}{s^2}
  ```

### `\units`

Typesets a physical unit expression in roman (upright) font, optionally preceded by a numeric value.

- **Literal:** `\units[9.8]{m/s^2}`
- **Inline:** $\units[9.8]{m/s^2}$
- **Block:**

  ```math
  \units[9.8]{m/s^2}
  ```

## amscd

### `@`

Arrow/connector specifier inside the CD commutative diagram environment. Forms like @>>>, @<<<, @VVV, @AAA produce directional arrows; @= and @| produce horizontal/vertical equals; @. produces an empty connector. Labels go between the repeated characters.

- **Literal:** `\begin{CD} A @>>> B \\ @VVV @VVV \\ C @>>> D \end{CD}`
- **Inline:** $\begin{CD} A @>>> B \\ @VVV @VVV \\ C @>>> D \end{CD}$
- **Block:**

  ```math
  \begin{CD} A @>>> B \\ @VVV @VVV \\ C @>>> D \end{CD}
  ```

### `CD`

Commutative diagram environment from the amscd package. Produces rectangular diagrams using @ arrow specifiers. Rows alternate between horizontal arrows and vertical arrows, separated by \\.

- **Literal:** `\begin{CD} A @>f>> B \\ @VgVV @VhVV \\ C @>k>> D \end{CD}`
- **Inline:** $\begin{CD} A @>f>> B \\ @VgVV @VhVV \\ C @>k>> D \end{CD}$
- **Block:**

  ```math
  \begin{CD} A @>f>> B \\ @VgVV @VhVV \\ C @>k>> D \end{CD}
  ```

### `\minCDarrowheight`

Sets the minimum height (length) of vertical arrows in CD commutative diagrams.

- **Literal:** `\minCDarrowheight{2em}`
- **Inline:** $\minCDarrowheight{2em}$
- **Block:**

  ```math
  \minCDarrowheight{2em}
  ```

### `\minCDarrowwidth`

Sets the minimum width (length) of horizontal arrows in CD commutative diagrams.

- **Literal:** `\minCDarrowwidth{2em}`
- **Inline:** $\minCDarrowwidth{2em}$
- **Block:**

  ```math
  \minCDarrowwidth{2em}
  ```

## bbm

### `\mathbbm`

Typesets math using the bbm blackboard-bold fonts.

- **Literal:** `\mathbbm{R}`
- **Inline:** $\mathbbm{R}$
- **Block:**

  ```math
  \mathbbm{R}
  ```

### `\mathbbmss`

Typesets math using the bbm blackboard-bold sans-serif fonts.

- **Literal:** `\mathbbmss{R}`
- **Inline:** $\mathbbmss{R}$
- **Block:**

  ```math
  \mathbbmss{R}
  ```

### `\mathbbmtt`

Typesets math using the bbm blackboard-bold typewriter (monospace) fonts.

- **Literal:** `\mathbbmtt{R}`
- **Inline:** $\mathbbmtt{R}$
- **Block:**

  ```math
  \mathbbmtt{R}
  ```

### `\mathversion`

Specifies whether to use the bold or normal versions of the bbm fonts for subsequent bbm commands.

- **Literal:** `\mathversion{bold}\mathbbm{N}`
- **Inline:** $\mathversion{bold}\mathbbm{N}$
- **Block:**

  ```math
  \mathversion{bold}\mathbbm{N}
  ```

## cancel

### `\bcancel`

Draws a diagonal strikethrough line from upper-left to lower-right through the argument (backward cancel slash).

- **Literal:** `\bcancel{x+1}`
- **Inline:** $\bcancel{x+1}$
- **Block:**

  ```math
  \bcancel{x+1}
  ```

### `\cancel`

Draws a diagonal strikethrough line from lower-left to upper-right through the argument.

- **Literal:** `\cancel{x+1}`
- **Inline:** $\cancel{x+1}$
- **Block:**

  ```math
  \cancel{x+1}
  ```

### `\cancelto`

Draws a diagonal arrow through the expression pointing toward the given value, indicating the expression approaches or cancels to that value.

- **Literal:** `\cancelto{0}{x+1}`
- **Inline:** $\cancelto{0}{x+1}$
- **Block:**

  ```math
  \cancelto{0}{x+1}
  ```

### `\xcancel`

Draws an X through the argument by combining both forward and backward diagonal strikethrough lines.

- **Literal:** `\xcancel{ABC}`
- **Inline:** $\xcancel{ABC}$
- **Block:**

  ```math
  \xcancel{ABC}
  ```

## color

### `\color`

Sets the color for subsequent math content within the current group. Acts as a switch: everything following it (until the end of the group) is rendered in the specified color.

- **Literal:** `{\color{red} x + y}`
- **Inline:** ${\color{red} x + y}$
- **Block:**

  ```math
  {\color{red} x + y}
  ```

### `\colorbox`

Produces a box with a colored background around the given content.

- **Literal:** `\colorbox{aqua}{$F=ma$}`
- **Inline:** $\colorbox{aqua}{$F=ma$}$
- **Block:**

  ```math
  \colorbox{aqua}{$F=ma$}
  ```

### `\definecolor`

Defines a named color that can be subsequently referenced by other color commands.

- **Literal:** `\definecolor{myblue}{RGB}{0,0,255}`
- **Inline:** $\definecolor{myblue}{RGB}{0,0,255}$
- **Block:**

  ```math
  \definecolor{myblue}{RGB}{0,0,255}
  ```

### `\fcolorbox`

Produces a framed colored box with a separate frame color and background color around the given content.

- **Literal:** `\fcolorbox{red}{aqua}{$F=ma$}`
- **Inline:** $\fcolorbox{red}{aqua}{$F=ma$}$
- **Block:**

  ```math
  \fcolorbox{red}{aqua}{$F=ma$}
  ```

### `\textcolor`

Colors a specific piece of math content without affecting surrounding content.

- **Literal:** `\textcolor{blue}{F=ma}`
- **Inline:** $\textcolor{blue}{F=ma}$
- **Block:**

  ```math
  \textcolor{blue}{F=ma}
  ```

## gensymb

### `\celsius`

Produces the degree Celsius symbol (degrees C). Works in both text and math mode.

- **Literal:** `37\,\celsius`
- **Inline:** $37\,\celsius$
- **Block:**

  ```math
  37\,\celsius
  ```

### `\degree`

Produces the degree symbol (the small raised circle, used for angles and temperatures). Works in both text and math mode.

- **Literal:** `360\degree`
- **Inline:** $360\degree$
- **Block:**

  ```math
  360\degree
  ```

### `\micro`

Produces the micro prefix symbol (the Greek letter mu used as an SI prefix, representing 10^-6). Works in both text and math mode.

- **Literal:** `\lambda = 10.6\,\micro\mathrm{m}`
- **Inline:** $\lambda = 10.6\,\micro\mathrm{m}$
- **Block:**

  ```math
  \lambda = 10.6\,\micro\mathrm{m}
  ```

### `\ohm`

Produces the ohm symbol (the Greek capital letter omega used as the SI unit of electrical resistance). Works in both text and math mode.

- **Literal:** `100\,\ohm`
- **Inline:** $100\,\ohm$
- **Block:**

  ```math
  100\,\ohm
  ```

### `\perthousand`

Produces the per mille (per thousand) symbol (similar to the percent sign but with two zeros after the slash, representing one-tenth of a percent). Works in both text and math mode.

- **Literal:** `5\perthousand`
- **Inline:** $5\perthousand$
- **Block:**

  ```math
  5\perthousand
  ```

## html

### `\class`

Attaches a CSS class name to the HTML element generated for the given math content, allowing CSS styling.

- **Literal:** `\class{highlight}{x + y}`
- **Inline:** $\class{highlight}{x + y}$
- **Block:**

  ```math
  \class{highlight}{x + y}
  ```

### `\cssId`

Attaches an HTML id attribute to the element generated for the given math content, enabling CSS styling or JavaScript access by ID.

- **Literal:** `\cssId{myEq}{x + y}`
- **Inline:** $\cssId{myEq}{x + y}$
- **Block:**

  ```math
  \cssId{myEq}{x + y}
  ```

### `\data`

Adds HTML data-* attributes to the element generated for the given math content.

- **Literal:** `\data{type=equation}{x = y}`
- **Inline:** $\data{type=equation}{x = y}$
- **Block:**

  ```math
  \data{type=equation}{x = y}
  ```

### `\href`

Renders the given math as a clickable hyperlink pointing to the specified URL.

- **Literal:** `\href{https://mathjax.org}{M^{A^{T^H}}}`
- **Inline:** $\href{https://mathjax.org}{M^{A^{T^H}}}$
- **Block:**

  ```math
  \href{https://mathjax.org}{M^{A^{T^H}}}
  ```

### `\style`

Applies inline CSS declarations to the HTML element generated for the given math content.

- **Literal:** `\style{color: red;}{x + y}`
- **Inline:** $\style{color: red;}{x + y}$
- **Block:**

  ```math
  \style{color: red;}{x + y}
  ```

## begingroup

### `\begingroup`

Starts a local namespace for macro definitions. Any macros defined between \begingroup and \endgroup are removed after the \endgroup is executed. The \begingroup and \endgroup need not appear in the same expression.

- **Literal:** `\begingroup \def\myvar{x} \myvar \endgroup`
- **Inline:** $\begingroup \def\myvar{x} \myvar \endgroup$
- **Block:**

  ```math
  \begingroup \def\myvar{x} \myvar \endgroup
  ```

### `\begingroupReset`

Closes all open \begingroup contexts, returning macro definitions to their pre-group state while preserving any \global definitions made within.

- **Literal:** `\begingroupReset`
- **Inline:** $\begingroupReset$
- **Block:**

  ```math
  \begingroupReset
  ```

### `\begingroupSandbox`

Removes all open \begingroup calls and starts a new local group, isolating subsequent macro definitions from previous ones. Cannot be redefined. Designed for multi-user environments like comment sections.

- **Literal:** `\begingroupSandbox`
- **Inline:** $\begingroupSandbox$
- **Block:**

  ```math
  \begingroupSandbox
  ```

### `\endgroup`

Ends a local namespace started by \begingroup. Any macros defined within the group are removed.

- **Literal:** `\begingroup \def\myvar{x} \myvar \endgroup`
- **Inline:** $\begingroup \def\myvar{x} \myvar \endgroup$
- **Block:**

  ```math
  \begingroup \def\myvar{x} \myvar \endgroup
  ```

### `\gdef`

Globally defines a macro, equivalent to \global\def. The definition persists outside of any \begingroup/\endgroup local scope.

- **Literal:** `\gdef\myconst{42} \myconst`
- **Inline:** $\gdef\myconst{42} \myconst$
- **Block:**

  ```math
  \gdef\myconst{42} \myconst
  ```

### `\global`

Prefix that makes the following definition or assignment global, so it persists outside the current group scope.

- **Literal:** `\global\def\myconst{42}`
- **Inline:** $\global\def\myconst{42}$
- **Block:**

  ```math
  \global\def\myconst{42}
  ```

## extpfeil

### `\Newextarrow`

Defines a new extensible arrow command. Takes the new control sequence name, left/right spacing (in math units), and a Unicode character code for the arrowhead.

- **Literal:** `\Newextarrow{\xhookrightarrow}{5,10}{0x21AA}`
- **Inline:** $\Newextarrow{\xhookrightarrow}{5,10}{0x21AA}$
- **Block:**

  ```math
  \Newextarrow{\xhookrightarrow}{5,10}{0x21AA}
  ```

### `\xlongequal`

Extensible equal sign (long equal arrow) that can carry text above and optionally below.

- **Literal:** `A \xlongequal{\text{def}} B`
- **Inline:** $A \xlongequal{\text{def}} B$
- **Block:**

  ```math
  A \xlongequal{\text{def}} B
  ```

### `\xmapsto`

Extensible maps-to arrow (|-->) that can carry text above and optionally below.

- **Literal:** `f \xmapsto{g} h`
- **Inline:** $f \xmapsto{g} h$
- **Block:**

  ```math
  f \xmapsto{g} h
  ```

### `\xtofrom`

Extensible bidirectional arrow (to-from) that can carry text above and optionally below.

- **Literal:** `A \xtofrom{f} B`
- **Inline:** $A \xtofrom{f} B$
- **Block:**

  ```math
  A \xtofrom{f} B
  ```

### `\xtwoheadleftarrow`

Extensible two-headed left arrow (surjection arrow) that can carry text above and optionally below.

- **Literal:** `B \xtwoheadleftarrow{f} A`
- **Inline:** $B \xtwoheadleftarrow{f} A$
- **Block:**

  ```math
  B \xtwoheadleftarrow{f} A
  ```

### `\xtwoheadrightarrow`

Extensible two-headed right arrow (surjection arrow) that can carry text above and optionally below.

- **Literal:** `A \xtwoheadrightarrow{f} B`
- **Inline:** $A \xtwoheadrightarrow{f} B$
- **Block:**

  ```math
  A \xtwoheadrightarrow{f} B
  ```

## newcommand

### `\def`

Defines a new TeX macro (control sequence). The macro may accept up to nine arguments referenced as #1, #2, etc.

- **Literal:** `\def\sq#1{#1^2} \sq{x}`
- **Inline:** $\def\sq#1{#1^2} \sq{x}$
- **Block:**

  ```math
  \def\sq#1{#1^2} \sq{x}
  ```

### `\let`

Copies (aliases) an existing command's current definition to a new name at the token level, without creating a wrapper macro. Useful for saving a command's definition before redefining it.

- **Literal:** `\let\oldfrac=\frac \def\frac#1#2{\oldfrac{#1}{#2}}`
- **Inline:** $\let\oldfrac=\frac \def\frac#1#2{\oldfrac{#1}{#2}}$
- **Block:**

  ```math
  \let\oldfrac=\frac \def\frac#1#2{\oldfrac{#1}{#2}}
  ```

### `\newcommand`

Defines a new LaTeX command. Raises an error if the command name already exists (use \renewcommand to redefine). Supports optional and required arguments.

- **Literal:** `\newcommand{\vect}[1]{\boldsymbol{#1}} \vect{v}`
- **Inline:** $\newcommand{\vect}[1]{\boldsymbol{#1}} \vect{v}$
- **Block:**

  ```math
  \newcommand{\vect}[1]{\boldsymbol{#1}} \vect{v}
  ```

### `\newenvironment`

Defines a new LaTeX environment (used with \begin{name} ... \end{name}). Raises an error if the environment name already exists.

- **Literal:** `\newenvironment{mymat}{\begin{pmatrix}}{\end{pmatrix}} \begin{mymat} 1 & 2 \\ 3 & 4 \end{mymat}`
- **Inline:** $\newenvironment{mymat}{\begin{pmatrix}}{\end{pmatrix}} \begin{mymat} 1 & 2 \\ 3 & 4 \end{mymat}$
- **Block:**

  ```math
  \newenvironment{mymat}{\begin{pmatrix}}{\end{pmatrix}} \begin{mymat} 1 & 2 \\ 3 & 4 \end{mymat}
  ```

### `\renewcommand`

Redefines an existing LaTeX command. Raises an error if the command does not already exist (use \newcommand to create new commands).

- **Literal:** `\renewcommand{\vec}[1]{\mathbf{#1}} \vec{v}`
- **Inline:** $\renewcommand{\vec}[1]{\mathbf{#1}} \vec{v}$
- **Block:**

  ```math
  \renewcommand{\vec}[1]{\mathbf{#1}} \vec{v}
  ```

### `\renewenvironment`

Redefines an existing LaTeX environment. Raises an error if the environment does not already exist.

- **Literal:** `\renewenvironment{quotation}{\small}{\par}`
- **Inline:** $\renewenvironment{quotation}{\small}{\par}$
- **Block:**

  ```math
  \renewenvironment{quotation}{\small}{\par}
  ```

## braket

### `\Bra`

Produces an auto-scaling bra vector in Dirac notation using \left and \right, so brackets grow to match the content height.

- **Literal:** `\Bra{\frac{\partial^2}{\partial t^2}}`
- **Inline:** $\Bra{\frac{\partial^2}{\partial t^2}}$
- **Block:**

  ```math
  \Bra{\frac{\partial^2}{\partial t^2}}
  ```

### `\Braket`

Produces an auto-scaling bra-ket expression in Dirac notation where brackets and inner separators expand to match the content.

- **Literal:** `\Braket{ \phi | \frac{\partial^2}{\partial t^2} | \psi }`
- **Inline:** $\Braket{ \phi | \frac{\partial^2}{\partial t^2} | \psi }$
- **Block:**

  ```math
  \Braket{ \phi | \frac{\partial^2}{\partial t^2} | \psi }
  ```

### `\Ket`

Produces an auto-scaling ket vector in Dirac notation using \left and \right, so brackets grow to match the content height.

- **Literal:** `\Ket{\frac{1}{\sqrt{2}}}`
- **Inline:** $\Ket{\frac{1}{\sqrt{2}}}$
- **Block:**

  ```math
  \Ket{\frac{1}{\sqrt{2}}}
  ```

### `\Ketbra`

Produces an auto-scaling ket-bra outer product (projection operator) in Dirac notation.

- **Literal:** `\Ketbra{\psi}{\phi}`
- **Inline:** $\Ketbra{\psi}{\phi}$
- **Block:**

  ```math
  \Ketbra{\psi}{\phi}
  ```

### `\Set`

Produces auto-scaling set-builder notation with curly braces and an expanding vertical bar separator.

- **Literal:** `\Set{ x \in \mathbf{R}^2 | 0 < {|x|} < 5 }`
- **Inline:** $\Set{ x \in \mathbf{R}^2 | 0 < {|x|} < 5 }$
- **Block:**

  ```math
  \Set{ x \in \mathbf{R}^2 | 0 < {|x|} < 5 }
  ```

### `\bra`

Produces a fixed-size bra vector in Dirac notation: a left angle bracket followed by the content and a vertical bar.

- **Literal:** `\bra{\phi}`
- **Inline:** $\bra{\phi}$
- **Block:**

  ```math
  \bra{\phi}
  ```

### `\braket`

Produces a fixed-size bra-ket inner product in Dirac notation: angle brackets enclosing two or more parts separated by a vertical bar.

- **Literal:** `\braket{\phi|\psi}`
- **Inline:** $\braket{\phi|\psi}$
- **Block:**

  ```math
  \braket{\phi|\psi}
  ```

### `\ket`

Produces a fixed-size ket vector in Dirac notation: a vertical bar followed by the content and a right angle bracket.

- **Literal:** `\ket{\psi}`
- **Inline:** $\ket{\psi}$
- **Block:**

  ```math
  \ket{\psi}
  ```

### `\ketbra`

Produces a fixed-size ket-bra outer product (projection operator) in Dirac notation.

- **Literal:** `\ketbra{\psi}{\phi}`
- **Inline:** $\ketbra{\psi}{\phi}$
- **Block:**

  ```math
  \ketbra{\psi}{\phi}
  ```

### `\set`

Produces fixed-size set-builder notation with curly braces and a vertical bar separator.

- **Literal:** `\set{x | x > 0}`
- **Inline:** $\set{x | x > 0}$
- **Block:**

  ```math
  \set{x | x > 0}
  ```

### `\|`

Within braket extension contexts (\Braket, \Set), produces an expandable double vertical bar separator. Outside braket contexts, acts as a double vertical bar symbol.

- **Literal:** `\Braket{ \phi \| \frac{\partial^2}{\partial t^2} \| \psi }`
- **Inline:** $\Braket{ \phi \| \frac{\partial^2}{\partial t^2} \| \psi }$
- **Block:**

  ```math
  \Braket{ \phi \| \frac{\partial^2}{\partial t^2} \| \psi }
  ```

## text-base

### `$`

Starts or ends inline math mode within a text context.

- **Literal:** `\text{The value $x = 2$ is given.}`
- **Inline:** $\text{The value $x = 2$ is given.}$
- **Block:**

  ```math
  \text{The value $x = 2$ is given.}
  ```

### `\"`

Produces a diaeresis (umlaut) accent over the following character.

- **Literal:** `\text{\"{o}}`
- **Inline:** $\text{\"{o}}$
- **Block:**

  ```math
  \text{\"{o}}
  ```

### `\'`

Produces an acute accent over the following character.

- **Literal:** `\text{\'{o}}`
- **Inline:** $\text{\'{o}}$
- **Block:**

  ```math
  \text{\'{o}}
  ```

### `\(`

Starts inline math mode within a text context.

- **Literal:** `\text{The value \(x = 2\) is given.}`
- **Inline:** $\text{The value \(x = 2\) is given.}$
- **Block:**

  ```math
  \text{The value \(x = 2\) is given.}
  ```

### `\.`

Produces a dot accent over the following character.

- **Literal:** `\text{\.{o}}`
- **Inline:** $\text{\.{o}}$
- **Block:**

  ```math
  \text{\.{o}}
  ```

### `\=`

Produces a macron (overbar) accent over the following character.

- **Literal:** `\text{\={o}}`
- **Inline:** $\text{\={o}}$
- **Block:**

  ```math
  \text{\={o}}
  ```

### `\^`

Produces a circumflex (hat) accent over the following character.

- **Literal:** `\text{\^{o}}`
- **Inline:** $\text{\^{o}}$
- **Block:**

  ```math
  \text{\^{o}}
  ```

### `\emph`

Emphasizes text, typically by switching between italic and upright (roman) style.

- **Literal:** `\text{\emph{important} result}`
- **Inline:** $\text{\emph{important} result}$
- **Block:**

  ```math
  \text{\emph{important} result}
  ```

### `\u`

Produces a breve accent (short arc) over the following character.

- **Literal:** `\text{\u{o}}`
- **Inline:** $\text{\u{o}}$
- **Block:**

  ```math
  \text{\u{o}}
  ```

### `\v`

Produces a caron (hacek) accent over the following character.

- **Literal:** `\text{\v{s}}`
- **Inline:** $\text{\v{s}}$
- **Block:**

  ```math
  \text{\v{s}}
  ```

### `\~`

Produces a tilde accent over the following character.

- **Literal:** `\text{\~{n}}`
- **Inline:** $\text{\~{n}}$
- **Block:**

  ```math
  \text{\~{n}}
  ```

## mhchem

### `\ce`

Formats chemical equations and formulae with proper typographical conventions: elements in upright font, variables italic, automatic handling of subscripts, superscripts, charges, bonds, and reaction arrows.

- **Literal:** `\ce{CO2 + C -> 2 CO}`
- **Inline:** $\ce{CO2 + C -> 2 CO}$
- **Block:**

  ```math
  \ce{CO2 + C -> 2 CO}
  ```

### `\mhchemBondDTD`

Internal mhchem macro that renders a special chemical bond symbol (dash-triple-dash variant, Unicode private use area U+E413). Not intended for direct user use; emitted by the mhchem parser when typesetting certain bond notations inside \ce.

- **Literal:** `\ce{A\bond{-~-}B}`
- **Inline:** $\ce{A\bond{-~-}B}$
- **Block:**

  ```math
  \ce{A\bond{-~-}B}
  ```

### `\mhchemBondTD`

Internal mhchem macro that renders a special chemical bond symbol (triple-dash variant, Unicode private use area U+E411). Not intended for direct user use; emitted by the mhchem parser when typesetting certain bond notations inside \ce.

- **Literal:** `\ce{A\bond{~-}B}`
- **Inline:** $\ce{A\bond{~-}B}$
- **Block:**

  ```math
  \ce{A\bond{~-}B}
  ```

### `\mhchemBondTDD`

Internal mhchem macro that renders a special chemical bond symbol (triple-dash-dash variant, Unicode private use area U+E412). Not intended for direct user use; emitted by the mhchem parser when typesetting certain bond notations inside \ce.

- **Literal:** `\ce{A\bond{~--}B}`
- **Inline:** $\ce{A\bond{~--}B}$
- **Block:**

  ```math
  \ce{A\bond{~--}B}
  ```

### `\mhchemleftarrow`

Internal mhchem macro that renders a left-pointing reaction arrow (Unicode private use area U+E42C with extensible arrow infrastructure). Emitted by the mhchem parser for the '<-' reaction arrow syntax inside \ce.

- **Literal:** `\ce{A <- B}`
- **Inline:** $\ce{A <- B}$
- **Block:**

  ```math
  \ce{A <- B}
  ```

### `\mhchemleftrightarrow`

Internal mhchem macro that renders a left-right (bidirectional) reaction arrow (Unicode private use area U+E42E). Emitted by the mhchem parser for bidirectional arrow syntax inside \ce.

- **Literal:** `\ce{A <-> B}`
- **Inline:** $\ce{A <-> B}$
- **Block:**

  ```math
  \ce{A <-> B}
  ```

### `\mhchemlongLeftrightharpoons`

Internal mhchem macro rendering a long pair of harpoons (left over right) for equilibrium notation, using stacked harpoon symbols. Takes no arguments.

- **Literal:** `\ce{A <=> B}`
- **Inline:** $\ce{A <=> B}$
- **Block:**

  ```math
  \ce{A <=> B}
  ```

### `\mhchemlongRightleftharpoons`

Internal mhchem macro rendering a long pair of harpoons (right dominant) for equilibrium notation (forward-biased). Takes no arguments.

- **Literal:** `\ce{A <=>> B}`
- **Inline:** $\ce{A <=>> B}$
- **Block:**

  ```math
  \ce{A <=>> B}
  ```

### `\mhchemlongleftarrow`

Internal mhchem macro rendering a long left-pointing reaction arrow used in chemical equations. Emitted by the mhchem parser; not intended for direct use.

- **Literal:** `\ce{A <- B}`
- **Inline:** $\ce{A <- B}$
- **Block:**

  ```math
  \ce{A <- B}
  ```

### `\mhchemlongleftrightarrow`

Internal mhchem macro rendering a long bidirectional reaction arrow used in chemical equations. Emitted by the mhchem parser; not intended for direct use.

- **Literal:** `\ce{A <-> B}`
- **Inline:** $\ce{A <-> B}$
- **Block:**

  ```math
  \ce{A <-> B}
  ```

### `\mhchemlongleftrightarrows`

Internal mhchem macro that renders a stacked pair of long arrows (right over left) for equilibrium notation. Defined as a TeX macro using \raise and \stackrel constructions. Takes no arguments.

- **Literal:** `\ce{A <--> B}`
- **Inline:** $\ce{A <--> B}$
- **Block:**

  ```math
  \ce{A <--> B}
  ```

### `\mhchemlongrightarrow`

Internal mhchem macro rendering a long right-pointing reaction arrow used in chemical equations. Emitted by the mhchem parser; not intended for direct use.

- **Literal:** `\ce{A -> B}`
- **Inline:** $\ce{A -> B}$
- **Block:**

  ```math
  \ce{A -> B}
  ```

### `\mhchemlongrightleftharpoons`

Internal mhchem macro rendering a long pair of harpoons (right over left) for equilibrium notation, using stacked harpoon symbols. Takes no arguments.

- **Literal:** `\ce{A <<=> B}`
- **Inline:** $\ce{A <<=> B}$
- **Block:**

  ```math
  \ce{A <<=> B}
  ```

### `\mhchemrightarrow`

Internal mhchem macro that renders a right-pointing reaction arrow (Unicode private use area U+E42D with extensible arrow infrastructure). Emitted by the mhchem parser for the '->' reaction arrow syntax inside \ce.

- **Literal:** `\ce{A -> B}`
- **Inline:** $\ce{A -> B}$
- **Block:**

  ```math
  \ce{A -> B}
  ```

### `\mhchemxLeftrightharpoons`

Internal mhchem macro rendering extensible left-right harpoons (equilibrium, left dominant) with support for text above/below. Emitted by the mhchem parser for annotated '<=>' equilibrium arrows inside \ce.

- **Literal:** `\ce{A <=>[cat] B}`
- **Inline:** $\ce{A <=>[cat] B}$
- **Block:**

  ```math
  \ce{A <=>[cat] B}
  ```

### `\mhchemxRightleftharpoons`

Internal mhchem macro rendering extensible right-left harpoons (equilibrium, right dominant, forward-biased) with support for text above/below. Emitted by the mhchem parser for annotated forward-biased harpoon arrows inside \ce.

- **Literal:** `\ce{A <=>>[cat] B}`
- **Inline:** $\ce{A <=>>[cat] B}$
- **Block:**

  ```math
  \ce{A <=>>[cat] B}
  ```

### `\mhchemxleftarrow`

Internal mhchem macro rendering an extensible left-pointing reaction arrow (supports text above/below). Emitted by the mhchem parser for annotated '<-' arrows inside \ce.

- **Literal:** `\ce{A <-[heat] B}`
- **Inline:** $\ce{A <-[heat] B}$
- **Block:**

  ```math
  \ce{A <-[heat] B}
  ```

### `\mhchemxleftrightarrow`

Internal mhchem macro rendering an extensible bidirectional reaction arrow (supports text above/below). Emitted by the mhchem parser for annotated '<->' arrows inside \ce.

- **Literal:** `\ce{A <->[H2O] B}`
- **Inline:** $\ce{A <->[H2O] B}$
- **Block:**

  ```math
  \ce{A <->[H2O] B}
  ```

### `\mhchemxleftrightarrows`

Internal mhchem macro rendering extensible stacked left-right arrows (equilibrium) with support for text above/below. Emitted by the mhchem parser for annotated '<-->' equilibrium arrows inside \ce.

- **Literal:** `\ce{A <-->[cat] B}`
- **Inline:** $\ce{A <-->[cat] B}$
- **Block:**

  ```math
  \ce{A <-->[cat] B}
  ```

### `\mhchemxrightarrow`

Internal mhchem macro rendering an extensible right-pointing reaction arrow (supports text above/below). Emitted by the mhchem parser for annotated '->' arrows inside \ce.

- **Literal:** `\ce{A ->[H2O] B}`
- **Inline:** $\ce{A ->[H2O] B}$
- **Block:**

  ```math
  \ce{A ->[H2O] B}
  ```

### `\mhchemxrightleftharpoons`

Internal mhchem macro rendering extensible right-left harpoons (equilibrium, right dominant biased toward left) with support for text above/below. Emitted by the mhchem parser for annotated harpoon arrows inside \ce.

- **Literal:** `\ce{A <<=>[ ] B}`
- **Inline:** $\ce{A <<=>[ ] B}$
- **Block:**

  ```math
  \ce{A <<=>[ ] B}
  ```

### `\pu`

Formats physical quantities and units following scientific typographical conventions (upright unit symbols, proper spacing between value and unit).

- **Literal:** `\pu{123 kJ/mol}`
- **Inline:** $\pu{123 kJ/mol}$
- **Block:**

  ```math
  \pu{123 kJ/mol}
  ```

### `\tripledash`

Renders three small horizontal dashes in a row, used to represent a triple bond in chemical structure notation within mhchem.

- **Literal:** `\ce{A\tripledash B}`
- **Inline:** $\ce{A\tripledash B}$
- **Block:**

  ```math
  \ce{A\tripledash B}
  ```

## bussproofs

### `\AXC`

Abbreviated form of \AxiomC. Creates an axiom (leaf node) of a proof tree, centered in the usual way.

- **Literal:** `\begin{prooftree} \AXC{$A$} \UIC{$A \lor B$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AXC{$A$} \UIC{$A \lor B$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AXC{$A$} \UIC{$A \lor B$} \end{prooftree}
  ```

### `\Axiom`

Creates an axiom (leaf node) of a proof tree in sequent-aligned style, using \fCenter to specify the alignment point.

- **Literal:** `\begin{prooftree} \Axiom$A \fCenter B$ \UnaryInf$A \fCenter B$ \end{prooftree}`
- **Inline:** $\begin{prooftree} \Axiom$A \fCenter B$ \UnaryInf$A \fCenter B$ \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \Axiom$A \fCenter B$ \UnaryInf$A \fCenter B$ \end{prooftree}
  ```

### `\AxiomC`

Creates an axiom (leaf node) of a proof tree, with the formula centered in the standard way.

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \BinaryInfC{$A \land B$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \BinaryInfC{$A \land B$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \BinaryInfC{$A \land B$} \end{prooftree}
  ```

### `\BIC`

Abbreviated form of \BinaryInfC. Creates a proof node with two premises, drawing an inference line above the conclusion.

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \BIC{$A \land B$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \BIC{$A \land B$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \BIC{$A \land B$} \end{prooftree}
  ```

### `\BinaryInf`

Creates a proof node with two premises in sequent-aligned style, using \fCenter to specify the alignment point.

- **Literal:** `\begin{prooftree} \Axiom$A \fCenter$ \Axiom$B \fCenter$ \BinaryInf$A, B \fCenter C$ \end{prooftree}`
- **Inline:** $\begin{prooftree} \Axiom$A \fCenter$ \Axiom$B \fCenter$ \BinaryInf$A, B \fCenter C$ \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \Axiom$A \fCenter$ \Axiom$B \fCenter$ \BinaryInf$A, B \fCenter C$ \end{prooftree}
  ```

### `\BinaryInfC`

Creates a proof node with two premises (binary inference rule), drawing an inference line above the conclusion.

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \BinaryInfC{$A \land B$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \BinaryInfC{$A \land B$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \BinaryInfC{$A \land B$} \end{prooftree}
  ```

### `\LL`

Abbreviated form of \LeftLabel. Attaches a text label to the left side of the next inference line.

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \LL{$\land$I} \BinaryInfC{$A \land B$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \LL{$\land$I} \BinaryInfC{$A \land B$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \LL{$\land$I} \BinaryInfC{$A \land B$} \end{prooftree}
  ```

### `\LeftLabel`

Attaches a text label to the left side of the next inference line.

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \LeftLabel{$L$} \UnaryInfC{$B$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \LeftLabel{$L$} \UnaryInfC{$B$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \LeftLabel{$L$} \UnaryInfC{$B$} \end{prooftree}
  ```

### `\QuaternaryInf`

Creates a proof node with four premises in sequent-aligned style, using \fCenter to specify the alignment point.

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \AxiomC{$D$} \QuaternaryInf$A,B,C,D \fCenter E$ \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \AxiomC{$D$} \QuaternaryInf$A,B,C,D \fCenter E$ \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \AxiomC{$D$} \QuaternaryInf$A,B,C,D \fCenter E$ \end{prooftree}
  ```

### `\QuaternaryInfC`

Creates a proof node with four premises (4-ary inference rule), drawing an inference line above the conclusion.

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \AxiomC{$D$} \QuaternaryInfC{$E$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \AxiomC{$D$} \QuaternaryInfC{$E$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \AxiomC{$D$} \QuaternaryInfC{$E$} \end{prooftree}
  ```

### `\QuinaryInf`

Creates a proof node with five premises in sequent-aligned style, using \fCenter to specify the alignment point.

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \AxiomC{$D$} \AxiomC{$E$} \QuinaryInf$A,B,C,D,E \fCenter F$ \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \AxiomC{$D$} \AxiomC{$E$} \QuinaryInf$A,B,C,D,E \fCenter F$ \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \AxiomC{$D$} \AxiomC{$E$} \QuinaryInf$A,B,C,D,E \fCenter F$ \end{prooftree}
  ```

### `\QuinaryInfC`

Creates a proof node with five premises (5-ary inference rule), drawing an inference line above the conclusion.

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \AxiomC{$D$} \AxiomC{$E$} \QuinaryInfC{$F$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \AxiomC{$D$} \AxiomC{$E$} \QuinaryInfC{$F$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \AxiomC{$D$} \AxiomC{$E$} \QuinaryInfC{$F$} \end{prooftree}
  ```

### `\RL`

Abbreviated form of \RightLabel. Attaches a text label to the right side of the next inference line.

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \RL{$\neg$I} \UnaryInfC{$\neg A$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \RL{$\neg$I} \UnaryInfC{$\neg A$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \RL{$\neg$I} \UnaryInfC{$\neg A$} \end{prooftree}
  ```

### `\RightLabel`

Attaches a text label to the right side of the next inference line.

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \RightLabel{$\land$I} \BinaryInfC{$A \land B$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \RightLabel{$\land$I} \BinaryInfC{$A \land B$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \RightLabel{$\land$I} \BinaryInfC{$A \land B$} \end{prooftree}
  ```

### `\TIC`

Abbreviated form of \TrinaryInfC. Creates a proof node with three premises, drawing an inference line above the conclusion.

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \TIC{$D$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \TIC{$D$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \TIC{$D$} \end{prooftree}
  ```

### `\TrinaryInf`

Creates a proof node with three premises in sequent-aligned style, using \fCenter to specify the alignment point.

- **Literal:** `\begin{prooftree} \Axiom$A \fCenter$ \Axiom$B \fCenter$ \Axiom$C \fCenter$ \TrinaryInf$A,B,C \fCenter D$ \end{prooftree}`
- **Inline:** $\begin{prooftree} \Axiom$A \fCenter$ \Axiom$B \fCenter$ \Axiom$C \fCenter$ \TrinaryInf$A,B,C \fCenter D$ \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \Axiom$A \fCenter$ \Axiom$B \fCenter$ \Axiom$C \fCenter$ \TrinaryInf$A,B,C \fCenter D$ \end{prooftree}
  ```

### `\TrinaryInfC`

Creates a proof node with three premises (ternary inference rule), drawing an inference line above the conclusion.

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \TrinaryInfC{$D$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \TrinaryInfC{$D$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \AxiomC{$C$} \TrinaryInfC{$D$} \end{prooftree}
  ```

### `\UIC`

Abbreviated form of \UnaryInfC. Creates a proof node with one premise, drawing an inference line above the conclusion.

- **Literal:** `\begin{prooftree} \AXC{$A$} \UIC{$A \lor B$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AXC{$A$} \UIC{$A \lor B$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AXC{$A$} \UIC{$A \lor B$} \end{prooftree}
  ```

### `\UnaryInf`

Creates a proof node with one premise in sequent-aligned style, using \fCenter to specify the alignment point.

- **Literal:** `\begin{prooftree} \Axiom$A \fCenter B$ \UnaryInf$A \fCenter B$ \end{prooftree}`
- **Inline:** $\begin{prooftree} \Axiom$A \fCenter B$ \UnaryInf$A \fCenter B$ \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \Axiom$A \fCenter B$ \UnaryInf$A \fCenter B$ \end{prooftree}
  ```

### `\UnaryInfC`

Creates a proof node with one premise (unary inference rule), drawing an inference line above the conclusion.

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \UnaryInfC{$A \lor B$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \UnaryInfC{$A \lor B$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \UnaryInfC{$A \lor B$} \end{prooftree}
  ```

### `\alwaysDashedLine`

Sets dashed horizontal inference lines for all subsequent inferences in the current proof tree.

- **Literal:** `\begin{prooftree} \alwaysDashedLine \AxiomC{A} \UnaryInfC{B} \end{prooftree}`
- **Inline:** $\begin{prooftree} \alwaysDashedLine \AxiomC{A} \UnaryInfC{B} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \alwaysDashedLine \AxiomC{A} \UnaryInfC{B} \end{prooftree}
  ```

### `\alwaysNoLine`

Suppresses horizontal inference lines for all subsequent inferences in the current proof tree.

- **Literal:** `\begin{prooftree} \alwaysNoLine \AxiomC{A} \UnaryInfC{B} \end{prooftree}`
- **Inline:** $\begin{prooftree} \alwaysNoLine \AxiomC{A} \UnaryInfC{B} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \alwaysNoLine \AxiomC{A} \UnaryInfC{B} \end{prooftree}
  ```

### `\alwaysRootAtBottom`

Sets the proof root (conclusion) at the bottom for all subsequent inferences, which is the default orientation.

- **Literal:** `\begin{prooftree} \alwaysRootAtBottom \AxiomC{A} \UnaryInfC{B} \end{prooftree}`
- **Inline:** $\begin{prooftree} \alwaysRootAtBottom \AxiomC{A} \UnaryInfC{B} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \alwaysRootAtBottom \AxiomC{A} \UnaryInfC{B} \end{prooftree}
  ```

### `\alwaysRootAtTop`

Sets the proof root (conclusion) at the top for all subsequent inferences, producing an upside-down tree.

- **Literal:** `\begin{prooftree} \alwaysRootAtTop \AxiomC{A} \UnaryInfC{B} \end{prooftree}`
- **Inline:** $\begin{prooftree} \alwaysRootAtTop \AxiomC{A} \UnaryInfC{B} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \alwaysRootAtTop \AxiomC{A} \UnaryInfC{B} \end{prooftree}
  ```

### `\alwaysSingleLine`

Resets inference lines to single solid lines for all subsequent inferences in the current proof tree.

- **Literal:** `\begin{prooftree} \alwaysSingleLine \AxiomC{A} \UnaryInfC{B} \end{prooftree}`
- **Inline:** $\begin{prooftree} \alwaysSingleLine \AxiomC{A} \UnaryInfC{B} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \alwaysSingleLine \AxiomC{A} \UnaryInfC{B} \end{prooftree}
  ```

### `\alwaysSolidLine`

Sets solid horizontal inference lines for all subsequent inferences in the current proof tree.

- **Literal:** `\begin{prooftree} \alwaysSolidLine \AxiomC{A} \UnaryInfC{B} \end{prooftree}`
- **Inline:** $\begin{prooftree} \alwaysSolidLine \AxiomC{A} \UnaryInfC{B} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \alwaysSolidLine \AxiomC{A} \UnaryInfC{B} \end{prooftree}
  ```

### `\dashedLine`

Makes the next inference line dashed (applies to the immediately following inference rule only).

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \dashedLine \UnaryInfC{$B$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \dashedLine \UnaryInfC{$B$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \dashedLine \UnaryInfC{$B$} \end{prooftree}
  ```

### `\fCenter`

Marks the alignment center point within sequent-style inference macros (\Axiom, \UnaryInf, etc.), allowing formulas to be vertically aligned by this point across inference steps.

- **Literal:** `\begin{prooftree} \Axiom$A \fCenter B$ \UnaryInf$A \fCenter B$ \end{prooftree}`
- **Inline:** $\begin{prooftree} \Axiom$A \fCenter B$ \UnaryInf$A \fCenter B$ \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \Axiom$A \fCenter B$ \UnaryInf$A \fCenter B$ \end{prooftree}
  ```

### `\noLine`

Suppresses the horizontal inference line for the next inference rule only.

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \noLine \UnaryInfC{$B$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \noLine \UnaryInfC{$B$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \noLine \UnaryInfC{$B$} \end{prooftree}
  ```

### `\rootAtBottom`

Places the proof root (conclusion) at the bottom for the next inference, which is the default orientation.

- **Literal:** `\begin{prooftree} \rootAtBottom \AxiomC{$A$} \UnaryInfC{$B$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \rootAtBottom \AxiomC{$A$} \UnaryInfC{$B$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \rootAtBottom \AxiomC{$A$} \UnaryInfC{$B$} \end{prooftree}
  ```

### `\rootAtTop`

Places the proof root (conclusion) at the top for the next inference, producing an inverted tree.

- **Literal:** `\begin{prooftree} \rootAtTop \AxiomC{$A$} \UnaryInfC{$B$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \rootAtTop \AxiomC{$A$} \UnaryInfC{$B$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \rootAtTop \AxiomC{$A$} \UnaryInfC{$B$} \end{prooftree}
  ```

### `\singleLine`

Resets the next inference line to a single solid line (the default style).

- **Literal:** `\begin{prooftree} \dashedLine \AxiomC{$A$} \singleLine \UnaryInfC{$B$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \dashedLine \AxiomC{$A$} \singleLine \UnaryInfC{$B$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \dashedLine \AxiomC{$A$} \singleLine \UnaryInfC{$B$} \end{prooftree}
  ```

### `\solidLine`

Makes the next inference line a solid horizontal line.

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \solidLine \UnaryInfC{$B$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \solidLine \UnaryInfC{$B$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \solidLine \UnaryInfC{$B$} \end{prooftree}
  ```

### `prooftree`

Environment that wraps a proof tree; all bussproofs inference macros must be enclosed within this environment.

- **Literal:** `\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \BinaryInfC{$A \land B$} \end{prooftree}`
- **Inline:** $\begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \BinaryInfC{$A \land B$} \end{prooftree}$
- **Block:**

  ```math
  \begin{prooftree} \AxiomC{$A$} \AxiomC{$B$} \BinaryInfC{$A \land B$} \end{prooftree}
  ```

## empheq

### `\empheqbigl`

Big left delimiter (generic) for use with the empheq environment. Produces a left delimiter that spans the inner box plus the math display, larger than the standard \empheql variant.

- **Literal:** `\begin{empheq}[left=\empheqbigl(, right=\empheqbigr)]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbigl(, right=\empheqbigr)]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbigl(, right=\empheqbigr)]{align} x &= 1 \end{empheq}
  ```

### `\empheqbiglVert`

Big left double vertical bar delimiter for use with the empheq environment. Produces a large left double vertical bar spanning the full height of the equation display.

- **Literal:** `\begin{empheq}[left=\empheqbiglVert, right=\empheqbigrVert]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbiglVert, right=\empheqbigrVert]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbiglVert, right=\empheqbigrVert]{align} x &= 1 \end{empheq}
  ```

### `\empheqbiglangle`

Big left angle bracket delimiter for use with the empheq environment. Produces a large left angle bracket spanning the full height of the equation display.

- **Literal:** `\begin{empheq}[left=\empheqbiglangle, right=\empheqbigrangle]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbiglangle, right=\empheqbigrangle]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbiglangle, right=\empheqbigrangle]{align} x &= 1 \end{empheq}
  ```

### `\empheqbiglbrace`

Big left curly brace delimiter for use with the empheq environment. Produces a large left curly brace spanning the full height of the equation display.

- **Literal:** `\begin{empheq}[left=\empheqbiglbrace]{align} E &= mc^2 \\ y &= mx + b \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbiglbrace]{align} E &= mc^2 \\ y &= mx + b \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbiglbrace]{align} E &= mc^2 \\ y &= mx + b \end{empheq}
  ```

### `\empheqbiglbrack`

Big left square bracket delimiter for use with the empheq environment. Produces a large left square bracket spanning the full height of the equation display.

- **Literal:** `\begin{empheq}[left=\empheqbiglbrack, right=\empheqbigrbrack]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbiglbrack, right=\empheqbigrbrack]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbiglbrack, right=\empheqbigrbrack]{align} x &= 1 \end{empheq}
  ```

### `\empheqbiglceil`

Big left ceiling bracket delimiter for use with the empheq environment. Produces a large left ceiling bracket spanning the full height of the equation display.

- **Literal:** `\begin{empheq}[left=\empheqbiglceil, right=\empheqbigrceil]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbiglceil, right=\empheqbigrceil]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbiglceil, right=\empheqbigrceil]{align} x &= 1 \end{empheq}
  ```

### `\empheqbiglfloor`

Big left floor bracket delimiter for use with the empheq environment. Produces a large left floor bracket spanning the full height of the equation display.

- **Literal:** `\begin{empheq}[left=\empheqbiglfloor, right=\empheqbigrfloor]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbiglfloor, right=\empheqbigrfloor]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbiglfloor, right=\empheqbigrfloor]{align} x &= 1 \end{empheq}
  ```

### `\empheqbiglparen`

Big left parenthesis delimiter for use with the empheq environment. Produces a large left parenthesis spanning the full height of the equation display.

- **Literal:** `\begin{empheq}[left=\empheqbiglparen, right=\empheqbigrparen]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbiglparen, right=\empheqbigrparen]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbiglparen, right=\empheqbigrparen]{align} x &= 1 \end{empheq}
  ```

### `\empheqbiglvert`

Big left single vertical bar delimiter for use with the empheq environment. Produces a large left vertical bar spanning the full height of the equation display.

- **Literal:** `\begin{empheq}[left=\empheqbiglvert, right=\empheqbigrvert]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbiglvert, right=\empheqbigrvert]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbiglvert, right=\empheqbigrvert]{align} x &= 1 \end{empheq}
  ```

### `\empheqbigr`

Big right delimiter (generic) for use with the empheq environment. Produces a right delimiter that spans the inner box plus the math display, larger than the standard \empheqr variant.

- **Literal:** `\begin{empheq}[left=\empheqbigl(, right=\empheqbigr)]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbigl(, right=\empheqbigr)]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbigl(, right=\empheqbigr)]{align} x &= 1 \end{empheq}
  ```

### `\empheqbigrVert`

Big right double vertical bar delimiter for use with the empheq environment. Produces a large right double vertical bar spanning the full height of the equation display.

- **Literal:** `\begin{empheq}[left=\empheqbiglVert, right=\empheqbigrVert]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbiglVert, right=\empheqbigrVert]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbiglVert, right=\empheqbigrVert]{align} x &= 1 \end{empheq}
  ```

### `\empheqbigrangle`

Big right angle bracket delimiter for use with the empheq environment. Produces a large right angle bracket spanning the full height of the equation display.

- **Literal:** `\begin{empheq}[left=\empheqbiglangle, right=\empheqbigrangle]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbiglangle, right=\empheqbigrangle]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbiglangle, right=\empheqbigrangle]{align} x &= 1 \end{empheq}
  ```

### `\empheqbigrbrace`

Big right curly brace delimiter for use with the empheq environment. Produces a large right curly brace spanning the full height of the equation display.

- **Literal:** `\begin{empheq}[left=\empheqbiglbrace, right=\empheqbigrbrace]{align} E &= mc^2 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbiglbrace, right=\empheqbigrbrace]{align} E &= mc^2 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbiglbrace, right=\empheqbigrbrace]{align} E &= mc^2 \end{empheq}
  ```

### `\empheqbigrbrack`

Big right square bracket delimiter for use with the empheq environment. Produces a large right square bracket spanning the full height of the equation display.

- **Literal:** `\begin{empheq}[left=\empheqbiglbrack, right=\empheqbigrbrack]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbiglbrack, right=\empheqbigrbrack]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbiglbrack, right=\empheqbigrbrack]{align} x &= 1 \end{empheq}
  ```

### `\empheqbigrceil`

Big right ceiling bracket delimiter for use with the empheq environment. Produces a large right ceiling bracket spanning the full height of the equation display.

- **Literal:** `\begin{empheq}[left=\empheqbiglceil, right=\empheqbigrceil]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbiglceil, right=\empheqbigrceil]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbiglceil, right=\empheqbigrceil]{align} x &= 1 \end{empheq}
  ```

### `\empheqbigrfloor`

Big right floor bracket delimiter for use with the empheq environment. Produces a large right floor bracket spanning the full height of the equation display.

- **Literal:** `\begin{empheq}[left=\empheqbiglfloor, right=\empheqbigrfloor]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbiglfloor, right=\empheqbigrfloor]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbiglfloor, right=\empheqbigrfloor]{align} x &= 1 \end{empheq}
  ```

### `\empheqbigrparen`

Big right parenthesis delimiter for use with the empheq environment. Produces a large right parenthesis spanning the full height of the equation display.

- **Literal:** `\begin{empheq}[left=\empheqbiglparen, right=\empheqbigrparen]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbiglparen, right=\empheqbigrparen]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbiglparen, right=\empheqbigrparen]{align} x &= 1 \end{empheq}
  ```

### `\empheqbigrvert`

Big right single vertical bar delimiter for use with the empheq environment. Produces a large right vertical bar spanning the full height of the equation display.

- **Literal:** `\begin{empheq}[left=\empheqbiglvert, right=\empheqbigrvert]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqbiglvert, right=\empheqbigrvert]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqbiglvert, right=\empheqbigrvert]{align} x &= 1 \end{empheq}
  ```

### `\empheql`

Standard left delimiter (generic) for use with the empheq environment. Produces a left delimiter that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheql(, right=\empheqr)]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheql(, right=\empheqr)]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheql(, right=\empheqr)]{align} x &= 1 \end{empheq}
  ```

### `\empheqlVert`

Standard left double vertical bar delimiter for use with the empheq environment. Produces a left double vertical bar that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheqlVert, right=\empheqrVert]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqlVert, right=\empheqrVert]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqlVert, right=\empheqrVert]{align} x &= 1 \end{empheq}
  ```

### `\empheqlangle`

Standard left angle bracket delimiter for use with the empheq environment. Produces a left angle bracket that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheqlangle, right=\empheqrangle]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqlangle, right=\empheqrangle]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqlangle, right=\empheqrangle]{align} x &= 1 \end{empheq}
  ```

### `\empheqlbrace`

Standard left curly brace delimiter for use with the empheq environment. Produces a left curly brace that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheqlbrace]{align} E &= mc^2 \\ Y &= \sum_{n=1}^{\infty} \frac{1}{n^2} \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqlbrace]{align} E &= mc^2 \\ Y &= \sum_{n=1}^{\infty} \frac{1}{n^2} \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqlbrace]{align} E &= mc^2 \\ Y &= \sum_{n=1}^{\infty} \frac{1}{n^2} \end{empheq}
  ```

### `\empheqlbrack`

Standard left square bracket delimiter for use with the empheq environment. Produces a left square bracket that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheqlbrack, right=\empheqrbrack]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqlbrack, right=\empheqrbrack]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqlbrack, right=\empheqrbrack]{align} x &= 1 \end{empheq}
  ```

### `\empheqlceil`

Standard left ceiling bracket delimiter for use with the empheq environment. Produces a left ceiling bracket that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheqlceil, right=\empheqrceil]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqlceil, right=\empheqrceil]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqlceil, right=\empheqrceil]{align} x &= 1 \end{empheq}
  ```

### `\empheqlfloor`

Standard left floor bracket delimiter for use with the empheq environment. Produces a left floor bracket that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheqlfloor, right=\empheqrfloor]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqlfloor, right=\empheqrfloor]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqlfloor, right=\empheqrfloor]{align} x &= 1 \end{empheq}
  ```

### `\empheqlparen`

Standard left parenthesis delimiter for use with the empheq environment. Produces a left parenthesis that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheqlparen, right=\empheqrparen]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqlparen, right=\empheqrparen]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqlparen, right=\empheqrparen]{align} x &= 1 \end{empheq}
  ```

### `\empheqlvert`

Standard left single vertical bar delimiter for use with the empheq environment. Produces a left vertical bar that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheqlvert, right=\empheqrvert]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqlvert, right=\empheqrvert]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqlvert, right=\empheqrvert]{align} x &= 1 \end{empheq}
  ```

### `\empheqr`

Standard right delimiter (generic) for use with the empheq environment. Produces a right delimiter that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheql(, right=\empheqr)]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheql(, right=\empheqr)]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheql(, right=\empheqr)]{align} x &= 1 \end{empheq}
  ```

### `\empheqrVert`

Standard right double vertical bar delimiter for use with the empheq environment. Produces a right double vertical bar that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheqlVert, right=\empheqrVert]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqlVert, right=\empheqrVert]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqlVert, right=\empheqrVert]{align} x &= 1 \end{empheq}
  ```

### `\empheqrangle`

Standard right angle bracket delimiter for use with the empheq environment. Produces a right angle bracket that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheqlangle, right=\empheqrangle]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqlangle, right=\empheqrangle]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqlangle, right=\empheqrangle]{align} x &= 1 \end{empheq}
  ```

### `\empheqrbrace`

Standard right curly brace delimiter for use with the empheq environment. Produces a right curly brace that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheqlbrace, right=\empheqrbrace]{align} E &= mc^2 \\ Y &= \sum_{n=1}^{\infty} \frac{1}{n^2} \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqlbrace, right=\empheqrbrace]{align} E &= mc^2 \\ Y &= \sum_{n=1}^{\infty} \frac{1}{n^2} \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqlbrace, right=\empheqrbrace]{align} E &= mc^2 \\ Y &= \sum_{n=1}^{\infty} \frac{1}{n^2} \end{empheq}
  ```

### `\empheqrbrack`

Standard right square bracket delimiter for use with the empheq environment. Produces a right square bracket that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheqlbrack, right=\empheqrbrack]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqlbrack, right=\empheqrbrack]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqlbrack, right=\empheqrbrack]{align} x &= 1 \end{empheq}
  ```

### `\empheqrceil`

Standard right ceiling bracket delimiter for use with the empheq environment. Produces a right ceiling bracket that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheqlceil, right=\empheqrceil]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqlceil, right=\empheqrceil]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqlceil, right=\empheqrceil]{align} x &= 1 \end{empheq}
  ```

### `\empheqrfloor`

Standard right floor bracket delimiter for use with the empheq environment. Produces a right floor bracket that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheqlfloor, right=\empheqrfloor]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqlfloor, right=\empheqrfloor]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqlfloor, right=\empheqrfloor]{align} x &= 1 \end{empheq}
  ```

### `\empheqrparen`

Standard right parenthesis delimiter for use with the empheq environment. Produces a right parenthesis that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheqlparen, right=\empheqrparen]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqlparen, right=\empheqrparen]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqlparen, right=\empheqrparen]{align} x &= 1 \end{empheq}
  ```

### `\empheqrvert`

Standard right single vertical bar delimiter for use with the empheq environment. Produces a right vertical bar that auto-scales to match the height of the math display.

- **Literal:** `\begin{empheq}[left=\empheqlvert, right=\empheqrvert]{align} x &= 1 \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqlvert, right=\empheqrvert]{align} x &= 1 \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqlvert, right=\empheqrvert]{align} x &= 1 \end{empheq}
  ```

### `empheq`

Environment for emphasizing equations, providing a visual markup extension to amsmath. Allows placing delimiters or boxes around groups of aligned equations. Accepts left= and right= options to specify delimiter macros.

- **Literal:** `\begin{empheq}[left=\empheqlbrace, right=\empheqrbrace]{align} E &= mc^2 \\ Y &= \sum_{n=1}^{\infty} \frac{1}{n^2} \end{empheq}`
- **Inline:** $\begin{empheq}[left=\empheqlbrace, right=\empheqrbrace]{align} E &= mc^2 \\ Y &= \sum_{n=1}^{\infty} \frac{1}{n^2} \end{empheq}$
- **Block:**

  ```math
  \begin{empheq}[left=\empheqlbrace, right=\empheqrbrace]{align} E &= mc^2 \\ Y &= \sum_{n=1}^{\infty} \frac{1}{n^2} \end{empheq}
  ```

## upgreek

### `\Updelta`

Produces an upright uppercase Greek letter Delta (U+0394).

- **Literal:** `\Updelta`
- **Inline:** $\Updelta$
- **Block:**

  ```math
  \Updelta
  ```

### `\Upgamma`

Produces an upright uppercase Greek letter Gamma (U+0393).

- **Literal:** `\Upgamma`
- **Inline:** $\Upgamma$
- **Block:**

  ```math
  \Upgamma
  ```

### `\Uplambda`

Produces an upright uppercase Greek letter Lambda (U+039B).

- **Literal:** `\Uplambda`
- **Inline:** $\Uplambda$
- **Block:**

  ```math
  \Uplambda
  ```

### `\Upomega`

Produces an upright uppercase Greek letter Omega (U+03A9).

- **Literal:** `\Upomega`
- **Inline:** $\Upomega$
- **Block:**

  ```math
  \Upomega
  ```

### `\Upphi`

Produces an upright uppercase Greek letter Phi (U+03A6).

- **Literal:** `\Upphi`
- **Inline:** $\Upphi$
- **Block:**

  ```math
  \Upphi
  ```

### `\Uppi`

Produces an upright uppercase Greek letter Pi (U+03A0).

- **Literal:** `\Uppi`
- **Inline:** $\Uppi$
- **Block:**

  ```math
  \Uppi
  ```

### `\Uppsi`

Produces an upright uppercase Greek letter Psi (U+03A8).

- **Literal:** `\Uppsi`
- **Inline:** $\Uppsi$
- **Block:**

  ```math
  \Uppsi
  ```

### `\Upsigma`

Produces an upright uppercase Greek letter Sigma (U+03A3).

- **Literal:** `\Upsigma`
- **Inline:** $\Upsigma$
- **Block:**

  ```math
  \Upsigma
  ```

### `\Uptheta`

Produces an upright uppercase Greek letter Theta (U+0398).

- **Literal:** `\Uptheta`
- **Inline:** $\Uptheta$
- **Block:**

  ```math
  \Uptheta
  ```

### `\Upupsilon`

Produces an upright uppercase Greek letter Upsilon (U+03A5).

- **Literal:** `\Upupsilon`
- **Inline:** $\Upupsilon$
- **Block:**

  ```math
  \Upupsilon
  ```

### `\Upxi`

Produces an upright uppercase Greek letter Xi (U+039E).

- **Literal:** `\Upxi`
- **Inline:** $\Upxi$
- **Block:**

  ```math
  \Upxi
  ```

### `\upalpha`

Produces an upright (non-italic) lowercase Greek letter alpha (U+03B1).

- **Literal:** `\upalpha + \upbeta`
- **Inline:** $\upalpha + \upbeta$
- **Block:**

  ```math
  \upalpha + \upbeta
  ```

### `\upbeta`

Produces an upright (non-italic) lowercase Greek letter beta (U+03B2).

- **Literal:** `\upbeta`
- **Inline:** $\upbeta$
- **Block:**

  ```math
  \upbeta
  ```

### `\upchi`

Produces an upright (non-italic) lowercase Greek letter chi (U+03C7).

- **Literal:** `\upchi`
- **Inline:** $\upchi$
- **Block:**

  ```math
  \upchi
  ```

### `\updelta`

Produces an upright (non-italic) lowercase Greek letter delta (U+03B4).

- **Literal:** `\updelta`
- **Inline:** $\updelta$
- **Block:**

  ```math
  \updelta
  ```

### `\upepsilon`

Produces an upright (non-italic) lowercase Greek letter epsilon in its lunate/straight form (U+03F5).

- **Literal:** `\upepsilon`
- **Inline:** $\upepsilon$
- **Block:**

  ```math
  \upepsilon
  ```

### `\upeta`

Produces an upright (non-italic) lowercase Greek letter eta (U+03B7).

- **Literal:** `\upeta`
- **Inline:** $\upeta$
- **Block:**

  ```math
  \upeta
  ```

### `\upgamma`

Produces an upright (non-italic) lowercase Greek letter gamma (U+03B3).

- **Literal:** `\upgamma`
- **Inline:** $\upgamma$
- **Block:**

  ```math
  \upgamma
  ```

### `\upiota`

Produces an upright (non-italic) lowercase Greek letter iota (U+03B9).

- **Literal:** `\upiota`
- **Inline:** $\upiota$
- **Block:**

  ```math
  \upiota
  ```

### `\upkappa`

Produces an upright (non-italic) lowercase Greek letter kappa (U+03BA).

- **Literal:** `\upkappa`
- **Inline:** $\upkappa$
- **Block:**

  ```math
  \upkappa
  ```

### `\uplambda`

Produces an upright (non-italic) lowercase Greek letter lambda (U+03BB).

- **Literal:** `\uplambda`
- **Inline:** $\uplambda$
- **Block:**

  ```math
  \uplambda
  ```

### `\upmu`

Produces an upright (non-italic) lowercase Greek letter mu (U+03BC).

- **Literal:** `\upmu\text{m}`
- **Inline:** $\upmu\text{m}$
- **Block:**

  ```math
  \upmu\text{m}
  ```

### `\upnu`

Produces an upright (non-italic) lowercase Greek letter nu (U+03BD).

- **Literal:** `\upnu`
- **Inline:** $\upnu$
- **Block:**

  ```math
  \upnu
  ```

### `\upomega`

Produces an upright (non-italic) lowercase Greek letter omega (U+03C9).

- **Literal:** `\upomega`
- **Inline:** $\upomega$
- **Block:**

  ```math
  \upomega
  ```

### `\upomicron`

Produces an upright (non-italic) lowercase Greek letter omicron (U+03BF).

- **Literal:** `\upomicron`
- **Inline:** $\upomicron$
- **Block:**

  ```math
  \upomicron
  ```

### `\upphi`

Produces an upright (non-italic) lowercase Greek letter phi in its stroked/script form (U+03D5).

- **Literal:** `\upphi`
- **Inline:** $\upphi$
- **Block:**

  ```math
  \upphi
  ```

### `\uppi`

Produces an upright (non-italic) lowercase Greek letter pi (U+03C0).

- **Literal:** `\uppi`
- **Inline:** $\uppi$
- **Block:**

  ```math
  \uppi
  ```

### `\uppsi`

Produces an upright (non-italic) lowercase Greek letter psi (U+03C8).

- **Literal:** `\uppsi`
- **Inline:** $\uppsi$
- **Block:**

  ```math
  \uppsi
  ```

### `\uprho`

Produces an upright (non-italic) lowercase Greek letter rho (U+03C1).

- **Literal:** `\uprho`
- **Inline:** $\uprho$
- **Block:**

  ```math
  \uprho
  ```

### `\upsigma`

Produces an upright (non-italic) lowercase Greek letter sigma (U+03C3).

- **Literal:** `\upsigma`
- **Inline:** $\upsigma$
- **Block:**

  ```math
  \upsigma
  ```

### `\uptau`

Produces an upright (non-italic) lowercase Greek letter tau (U+03C4).

- **Literal:** `\uptau`
- **Inline:** $\uptau$
- **Block:**

  ```math
  \uptau
  ```

### `\uptheta`

Produces an upright (non-italic) lowercase Greek letter theta (U+03B8).

- **Literal:** `\uptheta`
- **Inline:** $\uptheta$
- **Block:**

  ```math
  \uptheta
  ```

### `\upupsilon`

Produces an upright (non-italic) lowercase Greek letter upsilon (U+03C5).

- **Literal:** `\upupsilon`
- **Inline:** $\upupsilon$
- **Block:**

  ```math
  \upupsilon
  ```

### `\upvarepsilon`

Produces an upright (non-italic) lowercase Greek variant epsilon (U+03B5).

- **Literal:** `\upvarepsilon`
- **Inline:** $\upvarepsilon$
- **Block:**

  ```math
  \upvarepsilon
  ```

### `\upvarphi`

Produces an upright (non-italic) lowercase Greek variant phi in its open/loop form (U+03C6).

- **Literal:** `\upvarphi`
- **Inline:** $\upvarphi$
- **Block:**

  ```math
  \upvarphi
  ```

### `\upvarpi`

Produces an upright (non-italic) lowercase Greek variant pi (U+03D6).

- **Literal:** `\upvarpi`
- **Inline:** $\upvarpi$
- **Block:**

  ```math
  \upvarpi
  ```

### `\upvarrho`

Produces an upright (non-italic) lowercase Greek variant rho (U+03F1).

- **Literal:** `\upvarrho`
- **Inline:** $\upvarrho$
- **Block:**

  ```math
  \upvarrho
  ```

### `\upvarsigma`

Produces an upright (non-italic) lowercase Greek variant sigma (U+03C2), the final/terminal sigma form.

- **Literal:** `\upvarsigma`
- **Inline:** $\upvarsigma$
- **Block:**

  ```math
  \upvarsigma
  ```

### `\upvartheta`

Produces an upright (non-italic) lowercase Greek variant theta (U+03D1).

- **Literal:** `\upvartheta`
- **Inline:** $\upvartheta$
- **Block:**

  ```math
  \upvartheta
  ```

### `\upxi`

Produces an upright (non-italic) lowercase Greek letter xi (U+03BE).

- **Literal:** `\upxi`
- **Inline:** $\upxi$
- **Block:**

  ```math
  \upxi
  ```

### `\upzeta`

Produces an upright (non-italic) lowercase Greek letter zeta (U+03B6).

- **Literal:** `\upzeta`
- **Inline:** $\upzeta$
- **Block:**

  ```math
  \upzeta
  ```

## bboldx

### `\bbDelta`

Blackboard bold uppercase Greek letter Delta, from the bboldx package.

- **Literal:** `\bbDelta`
- **Inline:** $\bbDelta$
- **Block:**

  ```math
  \bbDelta
  ```

### `\bbGamma`

Blackboard bold uppercase Greek letter Gamma, from the bboldx package.

- **Literal:** `\bbGamma`
- **Inline:** $\bbGamma$
- **Block:**

  ```math
  \bbGamma
  ```

### `\bbLambda`

Blackboard bold uppercase Greek letter Lambda, from the bboldx package.

- **Literal:** `\bbLambda`
- **Inline:** $\bbLambda$
- **Block:**

  ```math
  \bbLambda
  ```

### `\bbLangle`

Blackboard bold left angle bracket delimiter, from the bboldx package.

- **Literal:** `\bbLangle x \bbRangle`
- **Inline:** $\bbLangle x \bbRangle$
- **Block:**

  ```math
  \bbLangle x \bbRangle
  ```

### `\bbLbrack`

Blackboard bold left square bracket delimiter, from the bboldx package.

- **Literal:** `\bbLbrack x \bbRbrack`
- **Inline:** $\bbLbrack x \bbRbrack$
- **Block:**

  ```math
  \bbLbrack x \bbRbrack
  ```

### `\bbLparen`

Blackboard bold left parenthesis delimiter, from the bboldx package.

- **Literal:** `\bbLparen x \bbRparen`
- **Inline:** $\bbLparen x \bbRparen$
- **Block:**

  ```math
  \bbLparen x \bbRparen
  ```

### `\bbOmega`

Blackboard bold uppercase Greek letter Omega, from the bboldx package.

- **Literal:** `\bbOmega`
- **Inline:** $\bbOmega$
- **Block:**

  ```math
  \bbOmega
  ```

### `\bbPhi`

Blackboard bold uppercase Greek letter Phi, from the bboldx package.

- **Literal:** `\bbPhi`
- **Inline:** $\bbPhi$
- **Block:**

  ```math
  \bbPhi
  ```

### `\bbPi`

Blackboard bold uppercase Greek letter Pi, from the bboldx package.

- **Literal:** `\bbPi`
- **Inline:** $\bbPi$
- **Block:**

  ```math
  \bbPi
  ```

### `\bbPsi`

Blackboard bold uppercase Greek letter Psi, from the bboldx package.

- **Literal:** `\bbPsi`
- **Inline:** $\bbPsi$
- **Block:**

  ```math
  \bbPsi
  ```

### `\bbRangle`

Blackboard bold right angle bracket delimiter, from the bboldx package.

- **Literal:** `\bbLangle x \bbRangle`
- **Inline:** $\bbLangle x \bbRangle$
- **Block:**

  ```math
  \bbLangle x \bbRangle
  ```

### `\bbRbrack`

Blackboard bold right square bracket delimiter, from the bboldx package.

- **Literal:** `\bbLbrack x \bbRbrack`
- **Inline:** $\bbLbrack x \bbRbrack$
- **Block:**

  ```math
  \bbLbrack x \bbRbrack
  ```

### `\bbRparen`

Blackboard bold right parenthesis delimiter, from the bboldx package.

- **Literal:** `\bbLparen x \bbRparen`
- **Inline:** $\bbLparen x \bbRparen$
- **Block:**

  ```math
  \bbLparen x \bbRparen
  ```

### `\bbSigma`

Blackboard bold uppercase Greek letter Sigma, from the bboldx package.

- **Literal:** `\bbSigma`
- **Inline:** $\bbSigma$
- **Block:**

  ```math
  \bbSigma
  ```

### `\bbTheta`

Blackboard bold uppercase Greek letter Theta, from the bboldx package.

- **Literal:** `\bbTheta`
- **Inline:** $\bbTheta$
- **Block:**

  ```math
  \bbTheta
  ```

### `\bbUpsilon`

Blackboard bold uppercase Greek letter Upsilon, from the bboldx package.

- **Literal:** `\bbUpsilon`
- **Inline:** $\bbUpsilon$
- **Block:**

  ```math
  \bbUpsilon
  ```

### `\bbXi`

Blackboard bold uppercase Greek letter Xi, from the bboldx package.

- **Literal:** `\bbXi`
- **Inline:** $\bbXi$
- **Block:**

  ```math
  \bbXi
  ```

### `\bbalpha`

Blackboard bold lowercase Greek letter alpha, from the bboldx package.

- **Literal:** `\bbalpha`
- **Inline:** $\bbalpha$
- **Block:**

  ```math
  \bbalpha
  ```

### `\bbbeta`

Blackboard bold lowercase Greek letter beta, from the bboldx package.

- **Literal:** `\bbbeta`
- **Inline:** $\bbbeta$
- **Block:**

  ```math
  \bbbeta
  ```

### `\bbchi`

Blackboard bold lowercase Greek letter chi, from the bboldx package.

- **Literal:** `\bbchi`
- **Inline:** $\bbchi$
- **Block:**

  ```math
  \bbchi
  ```

### `\bbdelta`

Blackboard bold lowercase Greek letter delta, from the bboldx package.

- **Literal:** `\bbdelta`
- **Inline:** $\bbdelta$
- **Block:**

  ```math
  \bbdelta
  ```

### `\bbdotlessi`

Blackboard bold dotless lowercase i, from the bboldx package.

- **Literal:** `\bbdotlessi`
- **Inline:** $\bbdotlessi$
- **Block:**

  ```math
  \bbdotlessi
  ```

### `\bbdotlessj`

Blackboard bold dotless lowercase j, from the bboldx package.

- **Literal:** `\bbdotlessj`
- **Inline:** $\bbdotlessj$
- **Block:**

  ```math
  \bbdotlessj
  ```

### `\bbepsilon`

Blackboard bold lowercase Greek letter epsilon, from the bboldx package.

- **Literal:** `\bbepsilon`
- **Inline:** $\bbepsilon$
- **Block:**

  ```math
  \bbepsilon
  ```

### `\bbeta`

Blackboard bold lowercase Greek letter beta (alternate spelling), from the bboldx package.

- **Literal:** `\bbeta`
- **Inline:** $\bbeta$
- **Block:**

  ```math
  \bbeta
  ```

### `\bbgamma`

Blackboard bold lowercase Greek letter gamma, from the bboldx package.

- **Literal:** `\bbgamma`
- **Inline:** $\bbgamma$
- **Block:**

  ```math
  \bbgamma
  ```

### `\bbiota`

Blackboard bold lowercase Greek letter iota, from the bboldx package.

- **Literal:** `\bbiota`
- **Inline:** $\bbiota$
- **Block:**

  ```math
  \bbiota
  ```

### `\bbkappa`

Blackboard bold lowercase Greek letter kappa, from the bboldx package.

- **Literal:** `\bbkappa`
- **Inline:** $\bbkappa$
- **Block:**

  ```math
  \bbkappa
  ```

### `\bblambda`

Blackboard bold lowercase Greek letter lambda, from the bboldx package.

- **Literal:** `\bblambda`
- **Inline:** $\bblambda$
- **Block:**

  ```math
  \bblambda
  ```

### `\bbmu`

Blackboard bold lowercase Greek letter mu, from the bboldx package.

- **Literal:** `\bbmu`
- **Inline:** $\bbmu$
- **Block:**

  ```math
  \bbmu
  ```

### `\bbnu`

Blackboard bold lowercase Greek letter nu, from the bboldx package.

- **Literal:** `\bbnu`
- **Inline:** $\bbnu$
- **Block:**

  ```math
  \bbnu
  ```

### `\bbomega`

Blackboard bold lowercase Greek letter omega, from the bboldx package.

- **Literal:** `\bbomega`
- **Inline:** $\bbomega$
- **Block:**

  ```math
  \bbomega
  ```

### `\bbphi`

Blackboard bold lowercase Greek letter phi, from the bboldx package.

- **Literal:** `\bbphi`
- **Inline:** $\bbphi$
- **Block:**

  ```math
  \bbphi
  ```

### `\bbpi`

Blackboard bold lowercase Greek letter pi, from the bboldx package.

- **Literal:** `\bbpi`
- **Inline:** $\bbpi$
- **Block:**

  ```math
  \bbpi
  ```

### `\bbpsi`

Blackboard bold lowercase Greek letter psi, from the bboldx package.

- **Literal:** `\bbpsi`
- **Inline:** $\bbpsi$
- **Block:**

  ```math
  \bbpsi
  ```

### `\bbrho`

Blackboard bold lowercase Greek letter rho, from the bboldx package.

- **Literal:** `\bbrho`
- **Inline:** $\bbrho$
- **Block:**

  ```math
  \bbrho
  ```

### `\bbsigma`

Blackboard bold lowercase Greek letter sigma, from the bboldx package.

- **Literal:** `\bbsigma`
- **Inline:** $\bbsigma$
- **Block:**

  ```math
  \bbsigma
  ```

### `\bbtau`

Blackboard bold lowercase Greek letter tau, from the bboldx package.

- **Literal:** `\bbtau`
- **Inline:** $\bbtau$
- **Block:**

  ```math
  \bbtau
  ```

### `\bbtheta`

Blackboard bold lowercase Greek letter theta, from the bboldx package.

- **Literal:** `\bbtheta`
- **Inline:** $\bbtheta$
- **Block:**

  ```math
  \bbtheta
  ```

### `\bbupsilon`

Blackboard bold lowercase Greek letter upsilon, from the bboldx package.

- **Literal:** `\bbupsilon`
- **Inline:** $\bbupsilon$
- **Block:**

  ```math
  \bbupsilon
  ```

### `\bbxi`

Blackboard bold lowercase Greek letter xi, from the bboldx package.

- **Literal:** `\bbxi`
- **Inline:** $\bbxi$
- **Block:**

  ```math
  \bbxi
  ```

### `\bbzeta`

Blackboard bold lowercase Greek letter zeta, from the bboldx package.

- **Literal:** `\bbzeta`
- **Inline:** $\bbzeta$
- **Block:**

  ```math
  \bbzeta
  ```

### `\bfbbDelta`

Bold blackboard bold uppercase Greek letter Delta. Produces a double-struck bold version of the capital Greek letter Delta (similar to \mathbfbb{\Delta}).

- **Literal:** `\bfbbDelta`
- **Inline:** $\bfbbDelta$
- **Block:**

  ```math
  \bfbbDelta
  ```

### `\bfbbGamma`

Bold blackboard bold uppercase Greek letter Gamma. Produces a double-struck bold version of the capital Greek letter Gamma.

- **Literal:** `\bfbbGamma`
- **Inline:** $\bfbbGamma$
- **Block:**

  ```math
  \bfbbGamma
  ```

### `\bfbbLambda`

Bold blackboard bold uppercase Greek letter Lambda. Produces a double-struck bold version of the capital Greek letter Lambda.

- **Literal:** `\bfbbLambda`
- **Inline:** $\bfbbLambda$
- **Block:**

  ```math
  \bfbbLambda
  ```

### `\bfbbLangle`

Bold blackboard bold left angle bracket delimiter. Produces a double-struck bold version of the left angle bracket.

- **Literal:** `\bfbbLangle x \bfbbRangle`
- **Inline:** $\bfbbLangle x \bfbbRangle$
- **Block:**

  ```math
  \bfbbLangle x \bfbbRangle
  ```

### `\bfbbLbrack`

Bold blackboard bold left square bracket delimiter. Produces a double-struck bold version of the left square bracket.

- **Literal:** `\bfbbLbrack x \bfbbRbrack`
- **Inline:** $\bfbbLbrack x \bfbbRbrack$
- **Block:**

  ```math
  \bfbbLbrack x \bfbbRbrack
  ```

### `\bfbbLparen`

Bold blackboard bold left parenthesis delimiter. Produces a double-struck bold version of the left parenthesis.

- **Literal:** `\bfbbLparen x \bfbbRparen`
- **Inline:** $\bfbbLparen x \bfbbRparen$
- **Block:**

  ```math
  \bfbbLparen x \bfbbRparen
  ```

### `\bfbbOmega`

Bold blackboard bold uppercase Greek letter Omega. Produces a double-struck bold version of the capital Greek letter Omega.

- **Literal:** `\bfbbOmega`
- **Inline:** $\bfbbOmega$
- **Block:**

  ```math
  \bfbbOmega
  ```

### `\bfbbPhi`

Bold blackboard bold uppercase Greek letter Phi. Produces a double-struck bold version of the capital Greek letter Phi.

- **Literal:** `\bfbbPhi`
- **Inline:** $\bfbbPhi$
- **Block:**

  ```math
  \bfbbPhi
  ```

### `\bfbbPi`

Bold blackboard bold uppercase Greek letter Pi. Produces a double-struck bold version of the capital Greek letter Pi.

- **Literal:** `\bfbbPi`
- **Inline:** $\bfbbPi$
- **Block:**

  ```math
  \bfbbPi
  ```

### `\bfbbPsi`

Bold blackboard bold uppercase Greek letter Psi. Produces a double-struck bold version of the capital Greek letter Psi.

- **Literal:** `\bfbbPsi`
- **Inline:** $\bfbbPsi$
- **Block:**

  ```math
  \bfbbPsi
  ```

### `\bfbbRangle`

Bold blackboard bold right angle bracket delimiter. Produces a double-struck bold version of the right angle bracket.

- **Literal:** `\bfbbLangle x \bfbbRangle`
- **Inline:** $\bfbbLangle x \bfbbRangle$
- **Block:**

  ```math
  \bfbbLangle x \bfbbRangle
  ```

### `\bfbbRbrack`

Bold blackboard bold right square bracket delimiter. Produces a double-struck bold version of the right square bracket.

- **Literal:** `\bfbbLbrack x \bfbbRbrack`
- **Inline:** $\bfbbLbrack x \bfbbRbrack$
- **Block:**

  ```math
  \bfbbLbrack x \bfbbRbrack
  ```

### `\bfbbRparen`

Bold blackboard bold right parenthesis delimiter. Produces a double-struck bold version of the right parenthesis.

- **Literal:** `\bfbbLparen x \bfbbRparen`
- **Inline:** $\bfbbLparen x \bfbbRparen$
- **Block:**

  ```math
  \bfbbLparen x \bfbbRparen
  ```

### `\bfbbSigma`

Bold blackboard bold uppercase Greek letter Sigma. Produces a double-struck bold version of the capital Greek letter Sigma.

- **Literal:** `\bfbbSigma`
- **Inline:** $\bfbbSigma$
- **Block:**

  ```math
  \bfbbSigma
  ```

### `\bfbbTheta`

Bold blackboard bold uppercase Greek letter Theta. Produces a double-struck bold version of the capital Greek letter Theta.

- **Literal:** `\bfbbTheta`
- **Inline:** $\bfbbTheta$
- **Block:**

  ```math
  \bfbbTheta
  ```

### `\bfbbUpsilon`

Bold blackboard bold uppercase Greek letter Upsilon. Produces a double-struck bold version of the capital Greek letter Upsilon.

- **Literal:** `\bfbbUpsilon`
- **Inline:** $\bfbbUpsilon$
- **Block:**

  ```math
  \bfbbUpsilon
  ```

### `\bfbbXi`

Bold blackboard bold uppercase Greek letter Xi. Produces a double-struck bold version of the capital Greek letter Xi.

- **Literal:** `\bfbbXi`
- **Inline:** $\bfbbXi$
- **Block:**

  ```math
  \bfbbXi
  ```

### `\bfbbalpha`

Bold blackboard bold lowercase Greek letter alpha, from the bboldx package.

- **Literal:** `\bfbbalpha`
- **Inline:** $\bfbbalpha$
- **Block:**

  ```math
  \bfbbalpha
  ```

### `\bfbbbeta`

Bold blackboard bold lowercase Greek letter beta, from the bboldx package.

- **Literal:** `\bfbbbeta`
- **Inline:** $\bfbbbeta$
- **Block:**

  ```math
  \bfbbbeta
  ```

### `\bfbbchi`

Bold blackboard bold lowercase Greek letter chi, from the bboldx package.

- **Literal:** `\bfbbchi`
- **Inline:** $\bfbbchi$
- **Block:**

  ```math
  \bfbbchi
  ```

### `\bfbbdelta`

Bold blackboard bold lowercase Greek letter delta. Produces a double-struck bold version of the lowercase Greek letter delta.

- **Literal:** `\bfbbdelta`
- **Inline:** $\bfbbdelta$
- **Block:**

  ```math
  \bfbbdelta
  ```

### `\bfbbdotlessi`

Bold blackboard bold dotless i. Produces a double-struck bold version of the dotless letter i (used in mathematics to avoid clash with subscripts).

- **Literal:** `\bfbbdotlessi`
- **Inline:** $\bfbbdotlessi$
- **Block:**

  ```math
  \bfbbdotlessi
  ```

### `\bfbbdotlessj`

Bold blackboard bold dotless j. Produces a double-struck bold version of the dotless letter j.

- **Literal:** `\bfbbdotlessj`
- **Inline:** $\bfbbdotlessj$
- **Block:**

  ```math
  \bfbbdotlessj
  ```

### `\bfbbepsilon`

Bold blackboard bold lowercase Greek letter epsilon. Produces a double-struck bold version of the lowercase Greek letter epsilon.

- **Literal:** `\bfbbepsilon`
- **Inline:** $\bfbbepsilon$
- **Block:**

  ```math
  \bfbbepsilon
  ```

### `\bfbbeta`

Bold blackboard bold lowercase Greek letter beta. Produces a double-struck bold version of the lowercase Greek letter beta.

- **Literal:** `\bfbbeta`
- **Inline:** $\bfbbeta$
- **Block:**

  ```math
  \bfbbeta
  ```

### `\bfbbgamma`

Bold blackboard bold lowercase Greek letter gamma. Produces a double-struck bold version of the lowercase Greek letter gamma.

- **Literal:** `\bfbbgamma`
- **Inline:** $\bfbbgamma$
- **Block:**

  ```math
  \bfbbgamma
  ```

### `\bfbbiota`

Bold blackboard bold lowercase Greek letter iota. Produces a double-struck bold version of the lowercase Greek letter iota.

- **Literal:** `\bfbbiota`
- **Inline:** $\bfbbiota$
- **Block:**

  ```math
  \bfbbiota
  ```

### `\bfbbkappa`

Bold blackboard bold lowercase Greek letter kappa. Produces a double-struck bold version of the lowercase Greek letter kappa.

- **Literal:** `\bfbbkappa`
- **Inline:** $\bfbbkappa$
- **Block:**

  ```math
  \bfbbkappa
  ```

### `\bfbblambda`

Bold blackboard bold lowercase Greek letter lambda. Produces a double-struck bold version of the lowercase Greek letter lambda.

- **Literal:** `\bfbblambda`
- **Inline:** $\bfbblambda$
- **Block:**

  ```math
  \bfbblambda
  ```

### `\bfbbmu`

Bold blackboard bold lowercase Greek letter mu. Produces a double-struck bold version of the lowercase Greek letter mu.

- **Literal:** `\bfbbmu`
- **Inline:** $\bfbbmu$
- **Block:**

  ```math
  \bfbbmu
  ```

### `\bfbbnu`

Bold blackboard bold lowercase Greek letter nu. Produces a double-struck bold version of the lowercase Greek letter nu.

- **Literal:** `\bfbbnu`
- **Inline:** $\bfbbnu$
- **Block:**

  ```math
  \bfbbnu
  ```

### `\bfbbomega`

Bold blackboard bold lowercase Greek letter omega. Produces a double-struck bold version of the lowercase Greek letter omega.

- **Literal:** `\bfbbomega`
- **Inline:** $\bfbbomega$
- **Block:**

  ```math
  \bfbbomega
  ```

### `\bfbbphi`

Bold blackboard bold lowercase Greek letter phi. Produces a double-struck bold version of the lowercase Greek letter phi.

- **Literal:** `\bfbbphi`
- **Inline:** $\bfbbphi$
- **Block:**

  ```math
  \bfbbphi
  ```

### `\bfbbpi`

Bold blackboard bold lowercase Greek letter pi. Produces a double-struck bold version of the lowercase Greek letter pi.

- **Literal:** `\bfbbpi`
- **Inline:** $\bfbbpi$
- **Block:**

  ```math
  \bfbbpi
  ```

### `\bfbbpsi`

Bold blackboard bold lowercase Greek letter psi. Produces a double-struck bold version of the lowercase Greek letter psi.

- **Literal:** `\bfbbpsi`
- **Inline:** $\bfbbpsi$
- **Block:**

  ```math
  \bfbbpsi
  ```

### `\bfbbrho`

Bold blackboard bold lowercase Greek letter rho. Produces a double-struck bold version of the lowercase Greek letter rho.

- **Literal:** `\bfbbrho`
- **Inline:** $\bfbbrho$
- **Block:**

  ```math
  \bfbbrho
  ```

### `\bfbbsigma`

Bold blackboard bold lowercase Greek letter sigma. Produces a double-struck bold version of the lowercase Greek letter sigma.

- **Literal:** `\bfbbsigma`
- **Inline:** $\bfbbsigma$
- **Block:**

  ```math
  \bfbbsigma
  ```

### `\bfbbtau`

Bold blackboard bold lowercase Greek letter tau. Produces a double-struck bold version of the lowercase Greek letter tau.

- **Literal:** `\bfbbtau`
- **Inline:** $\bfbbtau$
- **Block:**

  ```math
  \bfbbtau
  ```

### `\bfbbtheta`

Bold blackboard bold lowercase Greek letter theta. Produces a double-struck bold version of the lowercase Greek letter theta.

- **Literal:** `\bfbbtheta`
- **Inline:** $\bfbbtheta$
- **Block:**

  ```math
  \bfbbtheta
  ```

### `\bfbbupsilon`

Bold blackboard bold lowercase Greek letter upsilon. Produces a double-struck bold version of the lowercase Greek letter upsilon.

- **Literal:** `\bfbbupsilon`
- **Inline:** $\bfbbupsilon$
- **Block:**

  ```math
  \bfbbupsilon
  ```

### `\bfbbxi`

Bold blackboard bold lowercase Greek letter xi. Produces a double-struck bold version of the lowercase Greek letter xi.

- **Literal:** `\bfbbxi`
- **Inline:** $\bfbbxi$
- **Block:**

  ```math
  \bfbbxi
  ```

### `\bfbbzeta`

Bold blackboard bold lowercase Greek letter zeta. Produces a double-struck bold version of the lowercase Greek letter zeta.

- **Literal:** `\bfbbzeta`
- **Inline:** $\bfbbzeta$
- **Block:**

  ```math
  \bfbbzeta
  ```

### `\imathbb`

Blackboard bold dotless i. Produces the bboldx double-struck version of the dotless letter i (imath) for use in subscripted expressions.

- **Literal:** `\imathbb_{k}`
- **Inline:** $\imathbb_{k}$
- **Block:**

  ```math
  \imathbb_{k}
  ```

### `\imathbfbb`

Bold blackboard bold dotless i. Produces the bboldx double-struck bold version of the dotless letter i (imath).

- **Literal:** `\imathbfbb_{k}`
- **Inline:** $\imathbfbb_{k}$
- **Block:**

  ```math
  \imathbfbb_{k}
  ```

### `\jmathbb`

Blackboard bold dotless j. Produces the bboldx double-struck version of the dotless letter j (jmath).

- **Literal:** `\jmathbb_{k}`
- **Inline:** $\jmathbb_{k}$
- **Block:**

  ```math
  \jmathbb_{k}
  ```

### `\jmathbfbb`

Bold blackboard bold dotless j. Produces the bboldx double-struck bold version of the dotless letter j (jmath).

- **Literal:** `\jmathbfbb_{k}`
- **Inline:** $\jmathbfbb_{k}$
- **Block:**

  ```math
  \jmathbfbb_{k}
  ```

### `\mathbb`

Blackboard bold (double-struck) font. When the bboldx extension is loaded, \mathbb is redefined to use the bboldx double-struck font characters, which include letters, digits, and some punctuation. For Greek letters, dedicated macros like \bbGamma must be used instead.

- **Literal:** `\mathbb{R}`
- **Inline:** $\mathbb{R}$
- **Block:**

  ```math
  \mathbb{R}
  ```

### `\mathbfbb`

Bold blackboard bold (double-struck bold) font. Applies the bboldx bold double-struck font to the argument, giving bold versions of letters, digits, and punctuation.

- **Literal:** `\mathbfbb{R}`
- **Inline:** $\mathbfbb{R}$
- **Block:**

  ```math
  \mathbfbb{R}
  ```

## text-bboldx

### `\itextbb`

Produces the dotless i character in blackboard bold (bboldx) text style. Expands to \txtbbdotlessi. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\itextbb}`
- **Inline:** $\text{\itextbb}$
- **Block:**

  ```math
  \text{\itextbb}
  ```

### `\itextbfbb`

Produces the dotless i character in bold blackboard bold (bboldx) text style. Expands to \txtbfbbdotlessi. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\itextbfbb}`
- **Inline:** $\text{\itextbfbb}$
- **Block:**

  ```math
  \text{\itextbfbb}
  ```

### `\jtextbb`

Produces the dotless j character in blackboard bold (bboldx) text style. Expands to \txtbbdotlessj. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\jtextbb}`
- **Inline:** $\text{\jtextbb}$
- **Block:**

  ```math
  \text{\jtextbb}
  ```

### `\jtextbfbb`

Produces the dotless j character in bold blackboard bold (bboldx) text style. Expands to \txtbfbbdotlessj. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\jtextbfbb}`
- **Inline:** $\text{\jtextbfbb}$
- **Block:**

  ```math
  \text{\jtextbfbb}
  ```

### `\textbb`

Renders its argument text in blackboard bold (bboldx) style. Text-mode counterpart to \mathbb. Selects the appropriate bboldx font variant based on configuration.

- **Literal:** `\text{\textbb{Hello}}`
- **Inline:** $\text{\textbb{Hello}}$
- **Block:**

  ```math
  \text{\textbb{Hello}}
  ```

### `\textbfbb`

Renders its argument text in bold blackboard bold (bboldx) style. Text-mode counterpart to \mathbfbb. Selects the bold bboldx font variant.

- **Literal:** `\text{\textbfbb{Hello}}`
- **Inline:** $\text{\textbfbb{Hello}}$
- **Block:**

  ```math
  \text{\textbfbb{Hello}}
  ```

### `\txtbbDelta`

Produces the uppercase Greek letter Delta in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbDelta}`
- **Inline:** $\text{\txtbbDelta}$
- **Block:**

  ```math
  \text{\txtbbDelta}
  ```

### `\txtbbGamma`

Produces the uppercase Greek letter Gamma in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbGamma}`
- **Inline:** $\text{\txtbbGamma}$
- **Block:**

  ```math
  \text{\txtbbGamma}
  ```

### `\txtbbLambda`

Produces the uppercase Greek letter Lambda in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbLambda}`
- **Inline:** $\text{\txtbbLambda}$
- **Block:**

  ```math
  \text{\txtbbLambda}
  ```

### `\txtbbLangle`

Produces a left angle bracket delimiter in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbLangle}`
- **Inline:** $\text{\txtbbLangle}$
- **Block:**

  ```math
  \text{\txtbbLangle}
  ```

### `\txtbbLbrack`

Produces a left bracket delimiter in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbLbrack}`
- **Inline:** $\text{\txtbbLbrack}$
- **Block:**

  ```math
  \text{\txtbbLbrack}
  ```

### `\txtbbLparen`

Produces a left parenthesis delimiter in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbLparen}`
- **Inline:** $\text{\txtbbLparen}$
- **Block:**

  ```math
  \text{\txtbbLparen}
  ```

### `\txtbbOmega`

Produces the uppercase Greek letter Omega in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbOmega}`
- **Inline:** $\text{\txtbbOmega}$
- **Block:**

  ```math
  \text{\txtbbOmega}
  ```

### `\txtbbPhi`

Produces the uppercase Greek letter Phi in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbPhi}`
- **Inline:** $\text{\txtbbPhi}$
- **Block:**

  ```math
  \text{\txtbbPhi}
  ```

### `\txtbbPi`

Produces the uppercase Greek letter Pi in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbPi}`
- **Inline:** $\text{\txtbbPi}$
- **Block:**

  ```math
  \text{\txtbbPi}
  ```

### `\txtbbPsi`

Produces the uppercase Greek letter Psi in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbPsi}`
- **Inline:** $\text{\txtbbPsi}$
- **Block:**

  ```math
  \text{\txtbbPsi}
  ```

### `\txtbbRangle`

Produces a right angle bracket delimiter in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbLangle x \txtbbRangle}`
- **Inline:** $\text{\txtbbLangle x \txtbbRangle}$
- **Block:**

  ```math
  \text{\txtbbLangle x \txtbbRangle}
  ```

### `\txtbbRbrack`

Produces a right bracket delimiter in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbLbrack x \txtbbRbrack}`
- **Inline:** $\text{\txtbbLbrack x \txtbbRbrack}$
- **Block:**

  ```math
  \text{\txtbbLbrack x \txtbbRbrack}
  ```

### `\txtbbRparen`

Produces a right parenthesis delimiter in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbLparen x \txtbbRparen}`
- **Inline:** $\text{\txtbbLparen x \txtbbRparen}$
- **Block:**

  ```math
  \text{\txtbbLparen x \txtbbRparen}
  ```

### `\txtbbSigma`

Produces the uppercase Greek letter Sigma in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbSigma}`
- **Inline:** $\text{\txtbbSigma}$
- **Block:**

  ```math
  \text{\txtbbSigma}
  ```

### `\txtbbTheta`

Produces the uppercase Greek letter Theta in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbTheta}`
- **Inline:** $\text{\txtbbTheta}$
- **Block:**

  ```math
  \text{\txtbbTheta}
  ```

### `\txtbbUpsilon`

Produces the uppercase Greek letter Upsilon in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbUpsilon}`
- **Inline:** $\text{\txtbbUpsilon}$
- **Block:**

  ```math
  \text{\txtbbUpsilon}
  ```

### `\txtbbXi`

Text-mode blackboard bold uppercase Greek letter Xi. Produces a double-struck capital Xi in text mode using the bboldx font.

- **Literal:** `\txtbbXi`
- **Inline:** $\txtbbXi$
- **Block:**

  ```math
  \txtbbXi
  ```

### `\txtbbalpha`

Produces the lowercase Greek letter alpha in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbalpha}`
- **Inline:** $\text{\txtbbalpha}$
- **Block:**

  ```math
  \text{\txtbbalpha}
  ```

### `\txtbbbeta`

Produces the lowercase Greek letter beta in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbbeta}`
- **Inline:** $\text{\txtbbbeta}$
- **Block:**

  ```math
  \text{\txtbbbeta}
  ```

### `\txtbbchi`

Produces the lowercase Greek letter chi in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbchi}`
- **Inline:** $\text{\txtbbchi}$
- **Block:**

  ```math
  \text{\txtbbchi}
  ```

### `\txtbbdelta`

Produces the lowercase Greek letter delta in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbdelta}`
- **Inline:** $\text{\txtbbdelta}$
- **Block:**

  ```math
  \text{\txtbbdelta}
  ```

### `\txtbbdotlessi`

Produces the dotless i character in blackboard bold (bboldx) text style. This is the character that \itextbb expands to.

- **Literal:** `\text{\txtbbdotlessi}`
- **Inline:** $\text{\txtbbdotlessi}$
- **Block:**

  ```math
  \text{\txtbbdotlessi}
  ```

### `\txtbbdotlessj`

Produces the dotless j character in blackboard bold (bboldx) text style. This is the character that \jtextbb expands to.

- **Literal:** `\text{\txtbbdotlessj}`
- **Inline:** $\text{\txtbbdotlessj}$
- **Block:**

  ```math
  \text{\txtbbdotlessj}
  ```

### `\txtbbepsilon`

Produces the lowercase Greek letter epsilon in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbepsilon}`
- **Inline:** $\text{\txtbbepsilon}$
- **Block:**

  ```math
  \text{\txtbbepsilon}
  ```

### `\txtbbeta`

Produces the lowercase Greek letter eta in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbeta}`
- **Inline:** $\text{\txtbbeta}$
- **Block:**

  ```math
  \text{\txtbbeta}
  ```

### `\txtbbgamma`

Produces the lowercase Greek letter gamma in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbgamma}`
- **Inline:** $\text{\txtbbgamma}$
- **Block:**

  ```math
  \text{\txtbbgamma}
  ```

### `\txtbbiota`

Produces the lowercase Greek letter iota in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbiota}`
- **Inline:** $\text{\txtbbiota}$
- **Block:**

  ```math
  \text{\txtbbiota}
  ```

### `\txtbbkappa`

Produces the lowercase Greek letter kappa in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbkappa}`
- **Inline:** $\text{\txtbbkappa}$
- **Block:**

  ```math
  \text{\txtbbkappa}
  ```

### `\txtbblambda`

Produces the lowercase Greek letter lambda in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbblambda}`
- **Inline:** $\text{\txtbblambda}$
- **Block:**

  ```math
  \text{\txtbblambda}
  ```

### `\txtbbmu`

Produces the lowercase Greek letter mu in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbmu}`
- **Inline:** $\text{\txtbbmu}$
- **Block:**

  ```math
  \text{\txtbbmu}
  ```

### `\txtbbnu`

Produces the lowercase Greek letter nu in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbnu}`
- **Inline:** $\text{\txtbbnu}$
- **Block:**

  ```math
  \text{\txtbbnu}
  ```

### `\txtbbomega`

Produces the lowercase Greek letter omega in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbomega}`
- **Inline:** $\text{\txtbbomega}$
- **Block:**

  ```math
  \text{\txtbbomega}
  ```

### `\txtbbphi`

Produces the lowercase Greek letter phi in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbphi}`
- **Inline:** $\text{\txtbbphi}$
- **Block:**

  ```math
  \text{\txtbbphi}
  ```

### `\txtbbpi`

Produces the lowercase Greek letter pi in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbpi}`
- **Inline:** $\text{\txtbbpi}$
- **Block:**

  ```math
  \text{\txtbbpi}
  ```

### `\txtbbpsi`

Produces the lowercase Greek letter psi in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbpsi}`
- **Inline:** $\text{\txtbbpsi}$
- **Block:**

  ```math
  \text{\txtbbpsi}
  ```

### `\txtbbrho`

Produces the lowercase Greek letter rho in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbrho}`
- **Inline:** $\text{\txtbbrho}$
- **Block:**

  ```math
  \text{\txtbbrho}
  ```

### `\txtbbsigma`

Produces the lowercase Greek letter sigma in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbsigma}`
- **Inline:** $\text{\txtbbsigma}$
- **Block:**

  ```math
  \text{\txtbbsigma}
  ```

### `\txtbbtau`

Produces the lowercase Greek letter tau in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbtau}`
- **Inline:** $\text{\txtbbtau}$
- **Block:**

  ```math
  \text{\txtbbtau}
  ```

### `\txtbbtheta`

Produces the lowercase Greek letter theta in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbtheta}`
- **Inline:** $\text{\txtbbtheta}$
- **Block:**

  ```math
  \text{\txtbbtheta}
  ```

### `\txtbbupsilon`

Produces the lowercase Greek letter upsilon in blackboard bold (bboldx) text style. Available only inside \text{} when both bboldx and textmacros extensions are loaded.

- **Literal:** `\text{\txtbbupsilon}`
- **Inline:** $\text{\txtbbupsilon}$
- **Block:**

  ```math
  \text{\txtbbupsilon}
  ```

### `\txtbbxi`

Text-mode blackboard bold lowercase Greek letter xi. Produces a double-struck lowercase xi in text mode using the bboldx font.

- **Literal:** `\txtbbxi`
- **Inline:** $\txtbbxi$
- **Block:**

  ```math
  \txtbbxi
  ```

### `\txtbbzeta`

Text-mode blackboard bold lowercase Greek letter zeta. Produces a double-struck lowercase zeta in text mode using the bboldx font.

- **Literal:** `\txtbbzeta`
- **Inline:** $\txtbbzeta$
- **Block:**

  ```math
  \txtbbzeta
  ```

### `\txtbfbbDelta`

Text-mode bold blackboard bold uppercase Greek letter Delta. Produces a bold double-struck capital Delta in text mode using the bboldx font.

- **Literal:** `\txtbfbbDelta`
- **Inline:** $\txtbfbbDelta$
- **Block:**

  ```math
  \txtbfbbDelta
  ```

### `\txtbfbbGamma`

Text-mode bold blackboard bold uppercase Greek letter Gamma. Produces a bold double-struck capital Gamma in text mode using the bboldx font.

- **Literal:** `\txtbfbbGamma`
- **Inline:** $\txtbfbbGamma$
- **Block:**

  ```math
  \txtbfbbGamma
  ```

### `\txtbfbbLambda`

Text-mode bold blackboard bold uppercase Greek letter Lambda. Produces a bold double-struck capital Lambda in text mode using the bboldx font.

- **Literal:** `\txtbfbbLambda`
- **Inline:** $\txtbfbbLambda$
- **Block:**

  ```math
  \txtbfbbLambda
  ```

### `\txtbfbbLangle`

Text-mode bold blackboard bold left angle bracket. Produces a bold double-struck left angle bracket in text mode using the bboldx font.

- **Literal:** `\txtbfbbLangle`
- **Inline:** $\txtbfbbLangle$
- **Block:**

  ```math
  \txtbfbbLangle
  ```

### `\txtbfbbLbrack`

Text-mode bold blackboard bold left square bracket. Produces a bold double-struck left bracket in text mode using the bboldx font.

- **Literal:** `\txtbfbbLbrack`
- **Inline:** $\txtbfbbLbrack$
- **Block:**

  ```math
  \txtbfbbLbrack
  ```

### `\txtbfbbLparen`

Text-mode bold blackboard bold left parenthesis. Produces a bold double-struck left parenthesis in text mode using the bboldx font.

- **Literal:** `\txtbfbbLparen`
- **Inline:** $\txtbfbbLparen$
- **Block:**

  ```math
  \txtbfbbLparen
  ```

### `\txtbfbbOmega`

Text-mode bold blackboard bold uppercase Greek letter Omega. Produces a bold double-struck capital Omega in text mode using the bboldx font.

- **Literal:** `\txtbfbbOmega`
- **Inline:** $\txtbfbbOmega$
- **Block:**

  ```math
  \txtbfbbOmega
  ```

### `\txtbfbbPhi`

Text-mode bold blackboard bold uppercase Greek letter Phi. Produces a bold double-struck capital Phi in text mode using the bboldx font.

- **Literal:** `\txtbfbbPhi`
- **Inline:** $\txtbfbbPhi$
- **Block:**

  ```math
  \txtbfbbPhi
  ```

### `\txtbfbbPi`

Text-mode bold blackboard bold uppercase Greek letter Pi. Produces a bold double-struck capital Pi in text mode using the bboldx font.

- **Literal:** `\txtbfbbPi`
- **Inline:** $\txtbfbbPi$
- **Block:**

  ```math
  \txtbfbbPi
  ```

### `\txtbfbbPsi`

Text-mode bold blackboard bold uppercase Greek letter Psi. Produces a bold double-struck capital Psi in text mode using the bboldx font.

- **Literal:** `\txtbfbbPsi`
- **Inline:** $\txtbfbbPsi$
- **Block:**

  ```math
  \txtbfbbPsi
  ```

### `\txtbfbbRangle`

Text-mode bold blackboard bold right angle bracket. Produces a bold double-struck right angle bracket in text mode using the bboldx font.

- **Literal:** `\txtbfbbRangle`
- **Inline:** $\txtbfbbRangle$
- **Block:**

  ```math
  \txtbfbbRangle
  ```

### `\txtbfbbRbrack`

Text-mode bold blackboard bold right square bracket. Produces a bold double-struck right bracket in text mode using the bboldx font.

- **Literal:** `\txtbfbbRbrack`
- **Inline:** $\txtbfbbRbrack$
- **Block:**

  ```math
  \txtbfbbRbrack
  ```

### `\txtbfbbRparen`

Text-mode bold blackboard bold right parenthesis. Produces a bold double-struck right parenthesis in text mode using the bboldx font.

- **Literal:** `\txtbfbbRparen`
- **Inline:** $\txtbfbbRparen$
- **Block:**

  ```math
  \txtbfbbRparen
  ```

### `\txtbfbbSigma`

Text-mode bold blackboard bold uppercase Greek letter Sigma. Produces a bold double-struck capital Sigma in text mode using the bboldx font.

- **Literal:** `\txtbfbbSigma`
- **Inline:** $\txtbfbbSigma$
- **Block:**

  ```math
  \txtbfbbSigma
  ```

### `\txtbfbbTheta`

Text-mode bold blackboard bold uppercase Greek letter Theta. Produces a bold double-struck capital Theta in text mode using the bboldx font.

- **Literal:** `\txtbfbbTheta`
- **Inline:** $\txtbfbbTheta$
- **Block:**

  ```math
  \txtbfbbTheta
  ```

### `\txtbfbbUpsilon`

Text-mode bold blackboard bold uppercase Greek letter Upsilon. Produces a bold double-struck capital Upsilon in text mode using the bboldx font.

- **Literal:** `\txtbfbbUpsilon`
- **Inline:** $\txtbfbbUpsilon$
- **Block:**

  ```math
  \txtbfbbUpsilon
  ```

### `\txtbfbbXi`

Text-mode bold blackboard bold uppercase Greek letter Xi. Produces a bold double-struck capital Xi in text mode using the bboldx font.

- **Literal:** `\txtbfbbXi`
- **Inline:** $\txtbfbbXi$
- **Block:**

  ```math
  \txtbfbbXi
  ```

### `\txtbfbbalpha`

Text-mode bold blackboard bold lowercase Greek letter alpha. Produces a bold double-struck lowercase alpha in text mode using the bboldx font.

- **Literal:** `\txtbfbbalpha`
- **Inline:** $\txtbfbbalpha$
- **Block:**

  ```math
  \txtbfbbalpha
  ```

### `\txtbfbbbeta`

Text-mode bold blackboard bold lowercase Greek letter beta. Produces a bold double-struck lowercase beta in text mode using the bboldx font.

- **Literal:** `\txtbfbbbeta`
- **Inline:** $\txtbfbbbeta$
- **Block:**

  ```math
  \txtbfbbbeta
  ```

### `\txtbfbbchi`

Text-mode bold blackboard bold lowercase Greek letter chi. Produces a bold double-struck lowercase chi in text mode using the bboldx font.

- **Literal:** `\txtbfbbchi`
- **Inline:** $\txtbfbbchi$
- **Block:**

  ```math
  \txtbfbbchi
  ```

### `\txtbfbbdelta`

Text-mode bold blackboard bold lowercase Greek letter delta. Produces a bold double-struck lowercase delta in text mode using the bboldx font.

- **Literal:** `\txtbfbbdelta`
- **Inline:** $\txtbfbbdelta$
- **Block:**

  ```math
  \txtbfbbdelta
  ```

### `\txtbfbbdotlessi`

Text-mode bold blackboard bold dotless i. Produces a bold double-struck dotless letter i in text mode using the bboldx font. Used to avoid the dot clashing with accents.

- **Literal:** `\txtbfbbdotlessi`
- **Inline:** $\txtbfbbdotlessi$
- **Block:**

  ```math
  \txtbfbbdotlessi
  ```

### `\txtbfbbdotlessj`

Text-mode bold blackboard bold dotless j. Produces a bold double-struck dotless letter j in text mode using the bboldx font. Used to avoid the dot clashing with accents.

- **Literal:** `\txtbfbbdotlessj`
- **Inline:** $\txtbfbbdotlessj$
- **Block:**

  ```math
  \txtbfbbdotlessj
  ```

### `\txtbfbbepsilon`

Text-mode bold blackboard bold lowercase Greek letter epsilon. Produces a bold double-struck lowercase epsilon in text mode using the bboldx font.

- **Literal:** `\txtbfbbepsilon`
- **Inline:** $\txtbfbbepsilon$
- **Block:**

  ```math
  \txtbfbbepsilon
  ```

### `\txtbfbbeta`

Text-mode bold blackboard bold lowercase Greek letter eta. Produces a bold double-struck lowercase eta in text mode using the bboldx font.

- **Literal:** `\txtbfbbeta`
- **Inline:** $\txtbfbbeta$
- **Block:**

  ```math
  \txtbfbbeta
  ```

### `\txtbfbbgamma`

Text-mode bold blackboard bold lowercase Greek letter gamma. Produces a bold double-struck lowercase gamma in text mode using the bboldx font.

- **Literal:** `\txtbfbbgamma`
- **Inline:** $\txtbfbbgamma$
- **Block:**

  ```math
  \txtbfbbgamma
  ```

### `\txtbfbbiota`

Text-mode bold blackboard bold lowercase Greek letter iota. Produces a bold double-struck lowercase iota in text mode using the bboldx font.

- **Literal:** `\txtbfbbiota`
- **Inline:** $\txtbfbbiota$
- **Block:**

  ```math
  \txtbfbbiota
  ```

### `\txtbfbbkappa`

Text-mode bold blackboard bold lowercase Greek letter kappa. Produces a bold double-struck lowercase kappa in text mode using the bboldx font.

- **Literal:** `\txtbfbbkappa`
- **Inline:** $\txtbfbbkappa$
- **Block:**

  ```math
  \txtbfbbkappa
  ```

### `\txtbfbblambda`

Text-mode bold blackboard bold lowercase Greek letter lambda. Produces a bold double-struck lowercase lambda in text mode using the bboldx font.

- **Literal:** `\txtbfbblambda`
- **Inline:** $\txtbfbblambda$
- **Block:**

  ```math
  \txtbfbblambda
  ```

### `\txtbfbbmu`

Text-mode bold blackboard bold lowercase Greek letter mu. Produces a bold double-struck lowercase mu in text mode using the bboldx font.

- **Literal:** `\txtbfbbmu`
- **Inline:** $\txtbfbbmu$
- **Block:**

  ```math
  \txtbfbbmu
  ```

### `\txtbfbbnu`

Text-mode bold blackboard bold lowercase Greek letter nu. Produces a bold double-struck lowercase nu in text mode using the bboldx font.

- **Literal:** `\txtbfbbnu`
- **Inline:** $\txtbfbbnu$
- **Block:**

  ```math
  \txtbfbbnu
  ```

### `\txtbfbbomega`

Text-mode bold blackboard bold lowercase Greek letter omega. Produces a bold double-struck lowercase omega in text mode using the bboldx font.

- **Literal:** `\txtbfbbomega`
- **Inline:** $\txtbfbbomega$
- **Block:**

  ```math
  \txtbfbbomega
  ```

### `\txtbfbbphi`

Text-mode bold blackboard bold lowercase Greek letter phi. Produces a bold double-struck lowercase phi in text mode using the bboldx font.

- **Literal:** `\txtbfbbphi`
- **Inline:** $\txtbfbbphi$
- **Block:**

  ```math
  \txtbfbbphi
  ```

### `\txtbfbbpi`

Text-mode bold blackboard bold lowercase Greek letter pi. Produces a bold double-struck lowercase pi in text mode using the bboldx font.

- **Literal:** `\txtbfbbpi`
- **Inline:** $\txtbfbbpi$
- **Block:**

  ```math
  \txtbfbbpi
  ```

### `\txtbfbbpsi`

Text-mode bold blackboard bold lowercase Greek letter psi. Produces a bold double-struck lowercase psi in text mode using the bboldx font.

- **Literal:** `\txtbfbbpsi`
- **Inline:** $\txtbfbbpsi$
- **Block:**

  ```math
  \txtbfbbpsi
  ```

### `\txtbfbbrho`

Text-mode bold blackboard bold lowercase Greek letter rho. Produces a bold double-struck lowercase rho in text mode using the bboldx font.

- **Literal:** `\txtbfbbrho`
- **Inline:** $\txtbfbbrho$
- **Block:**

  ```math
  \txtbfbbrho
  ```

### `\txtbfbbsigma`

Text-mode bold blackboard bold lowercase Greek letter sigma. Produces a bold double-struck lowercase sigma in text mode using the bboldx font.

- **Literal:** `\txtbfbbsigma`
- **Inline:** $\txtbfbbsigma$
- **Block:**

  ```math
  \txtbfbbsigma
  ```

### `\txtbfbbtau`

Text-mode bold blackboard bold lowercase Greek letter tau. Produces a bold double-struck lowercase tau in text mode using the bboldx font.

- **Literal:** `\txtbfbbtau`
- **Inline:** $\txtbfbbtau$
- **Block:**

  ```math
  \txtbfbbtau
  ```

### `\txtbfbbtheta`

Text-mode bold blackboard bold lowercase Greek letter theta. Produces a bold double-struck lowercase theta in text mode using the bboldx font.

- **Literal:** `\txtbfbbtheta`
- **Inline:** $\txtbfbbtheta$
- **Block:**

  ```math
  \txtbfbbtheta
  ```

### `\txtbfbbupsilon`

Text-mode bold blackboard bold lowercase Greek letter upsilon. Produces a bold double-struck lowercase upsilon in text mode using the bboldx font.

- **Literal:** `\txtbfbbupsilon`
- **Inline:** $\txtbfbbupsilon$
- **Block:**

  ```math
  \txtbfbbupsilon
  ```

### `\txtbfbbxi`

Text-mode bold blackboard bold lowercase Greek letter xi. Produces a bold double-struck lowercase xi in text mode using the bboldx font.

- **Literal:** `\txtbfbbxi`
- **Inline:** $\txtbfbbxi$
- **Block:**

  ```math
  \txtbfbbxi
  ```

### `\txtbfbbzeta`

Text-mode bold blackboard bold lowercase Greek letter zeta. Produces a bold double-struck lowercase zeta in text mode using the bboldx font.

- **Literal:** `\txtbfbbzeta`
- **Inline:** $\txtbfbbzeta$
- **Block:**

  ```math
  \txtbfbbzeta
  ```

## mathtools

### `Bmatrix*`

Starred variant of the amsmath Bmatrix environment (curly brace delimiters). Accepts an optional column alignment argument, unlike the standard Bmatrix which always centers columns.

- **Literal:** `\begin{Bmatrix*}[r] -1 & 3 \\ 2 & -4 \end{Bmatrix*}`
- **Inline:** $\begin{Bmatrix*}[r] -1 & 3 \\ 2 & -4 \end{Bmatrix*}$
- **Block:**

  ```math
  \begin{Bmatrix*}[r] -1 & 3 \\ 2 & -4 \end{Bmatrix*}
  ```

### `Bsmallmatrix`

Small inline matrix with curly brace delimiters, analogous to the amsmath smallmatrix but with auto-scaling brace fences. Used for inline matrix expressions.

- **Literal:** `\begin{Bsmallmatrix} a & b \\ c & d \end{Bsmallmatrix}`
- **Inline:** $\begin{Bsmallmatrix} a & b \\ c & d \end{Bsmallmatrix}$
- **Block:**

  ```math
  \begin{Bsmallmatrix} a & b \\ c & d \end{Bsmallmatrix}
  ```

### `Bsmallmatrix*`

Starred variant of Bsmallmatrix (small inline curly brace matrix). Accepts an explicit column alignment argument.

- **Literal:** `\begin{Bsmallmatrix*}[r] a & -b \\ -c & d \end{Bsmallmatrix*}`
- **Inline:** $\begin{Bsmallmatrix*}[r] a & -b \\ -c & d \end{Bsmallmatrix*}$
- **Block:**

  ```math
  \begin{Bsmallmatrix*}[r] a & -b \\ -c & d \end{Bsmallmatrix*}
  ```

### `Vmatrix*`

Starred variant of the amsmath Vmatrix environment (double vertical bar delimiters). Accepts an optional column alignment argument.

- **Literal:** `\begin{Vmatrix*}[r] -1 & 3 \\ 2 & -4 \end{Vmatrix*}`
- **Inline:** $\begin{Vmatrix*}[r] -1 & 3 \\ 2 & -4 \end{Vmatrix*}$
- **Block:**

  ```math
  \begin{Vmatrix*}[r] -1 & 3 \\ 2 & -4 \end{Vmatrix*}
  ```

### `Vsmallmatrix`

Small inline matrix with double vertical bar delimiters, analogous to amsmath smallmatrix but with auto-scaling double vertical bar fences.

- **Literal:** `\begin{Vsmallmatrix} a & b \\ c & d \end{Vsmallmatrix}`
- **Inline:** $\begin{Vsmallmatrix} a & b \\ c & d \end{Vsmallmatrix}$
- **Block:**

  ```math
  \begin{Vsmallmatrix} a & b \\ c & d \end{Vsmallmatrix}
  ```

### `Vsmallmatrix*`

Starred variant of Vsmallmatrix (small inline double vertical bar matrix). Accepts an explicit column alignment argument.

- **Literal:** `\begin{Vsmallmatrix*}[r] a & -b \\ -c & d \end{Vsmallmatrix*}`
- **Inline:** $\begin{Vsmallmatrix*}[r] a & -b \\ -c & d \end{Vsmallmatrix*}$
- **Block:**

  ```math
  \begin{Vsmallmatrix*}[r] a & -b \\ -c & d \end{Vsmallmatrix*}
  ```

### `\:`

Inserts a medium space (medspace) in math mode, approximately 4/18 em wide.

- **Literal:** `a \: b`
- **Inline:** $a \: b$
- **Block:**

  ```math
  a \: b
  ```

### `\Aboxed`

Places a box around a formula spanning an alignment point (&) in an align environment, boxing content that crosses the alignment column.

- **Literal:** `\begin{align*} \Aboxed{f(x) &= \int h(x)\, dx} \end{align*}`
- **Inline:** $\begin{align*} \Aboxed{f(x) &= \int h(x)\, dx} \end{align*}$
- **Block:**

  ```math
  \begin{align*} \Aboxed{f(x) &= \int h(x)\, dx} \end{align*}
  ```

### `\Approxcolon`

Produces a relation symbol combining a double colon with an approximation sign.

- **Literal:** `a \Approxcolon b`
- **Inline:** $a \Approxcolon b$
- **Block:**

  ```math
  a \Approxcolon b
  ```

### `\ArrowBetweenLines`

Places an arrow symbol between two lines in an alignat environment, used to show implication or equivalence between equation steps.

- **Literal:** `\begin{alignat}{2} && a &= b \\ \ArrowBetweenLines && c &= d \end{alignat}`
- **Inline:** $\begin{alignat}{2} && a &= b \\ \ArrowBetweenLines && c &= d \end{alignat}$
- **Block:**

  ```math
  \begin{alignat}{2} && a &= b \\ \ArrowBetweenLines && c &= d \end{alignat}
  ```

### `\Colonapprox`

Produces a relation symbol: a double colon followed by an approximation sign.

- **Literal:** `a \Colonapprox b`
- **Inline:** $a \Colonapprox b$
- **Block:**

  ```math
  a \Colonapprox b
  ```

### `\Colondash`

Produces a relation symbol combining a double colon with a dash (minus sign).

- **Literal:** `a \Colondash b`
- **Inline:** $a \Colondash b$
- **Block:**

  ```math
  a \Colondash b
  ```

### `\Coloneq`

Produces a double-colon-equals relation symbol (::=). As of mathtools 2022+, equivalent to \Coloneqq.

- **Literal:** `x \Coloneq 5`
- **Inline:** $x \Coloneq 5$
- **Block:**

  ```math
  x \Coloneq 5
  ```

### `\Coloneqq`

Produces a double-colon-double-equals relation symbol (::=).

- **Literal:** `x \Coloneqq 5`
- **Inline:** $x \Coloneqq 5$
- **Block:**

  ```math
  x \Coloneqq 5
  ```

### `\Colonsim`

Produces a relation symbol combining a double colon with a tilde/similarity sign.

- **Literal:** `a \Colonsim b`
- **Inline:** $a \Colonsim b$
- **Block:**

  ```math
  a \Colonsim b
  ```

### `\Dashcolon`

Produces a relation symbol combining a dash with a double colon.

- **Literal:** `a \Dashcolon b`
- **Inline:** $a \Dashcolon b$
- **Block:**

  ```math
  a \Dashcolon b
  ```

### `\DeclarePairedDelimiter`

Declares a new macro that produces an auto-sizing or fixed-size matched pair of delimiters around its argument.

- **Literal:** `\DeclarePairedDelimiter{\abs}{\lvert}{\rvert}`
- **Inline:** $\DeclarePairedDelimiter{\abs}{\lvert}{\rvert}$
- **Block:**

  ```math
  \DeclarePairedDelimiter{\abs}{\lvert}{\rvert}
  ```

### `\DeclarePairedDelimiterX`

Extended version of \DeclarePairedDelimiter that supports multiple arguments and a body template.

- **Literal:** `\DeclarePairedDelimiterX{\inner}[2]{\langle}{\rangle}{#1, #2}`
- **Inline:** $\DeclarePairedDelimiterX{\inner}[2]{\langle}{\rangle}{#1, #2}$
- **Block:**

  ```math
  \DeclarePairedDelimiterX{\inner}[2]{\langle}{\rangle}{#1, #2}
  ```

### `\DeclarePairedDelimiterXPP`

Extended paired delimiter declaration with Pre-code and Post-code (singular form).

- **Literal:** `\DeclarePairedDelimiterXPP{\set}[1]{}{\{}{\}}{}{#1}`
- **Inline:** $\DeclarePairedDelimiterXPP{\set}[1]{}{\{}{\}}{}{#1}$
- **Block:**

  ```math
  \DeclarePairedDelimiterXPP{\set}[1]{}{\{}{\}}{}{#1}
  ```

### `\DeclarePairedDelimiters`

Plural variant of \DeclarePairedDelimiter in MathJax (historically a typo that was retained alongside the corrected singular form).

- **Literal:** `\DeclarePairedDelimiters{\norm}{\lVert}{\rVert}`
- **Inline:** $\DeclarePairedDelimiters{\norm}{\lVert}{\rVert}$
- **Block:**

  ```math
  \DeclarePairedDelimiters{\norm}{\lVert}{\rVert}
  ```

### `\DeclarePairedDelimitersX`

Extended version of \DeclarePairedDelimiters that supports multiple arguments and a body template, allowing more complex delimiter constructs.

- **Literal:** `\DeclarePairedDelimitersX{\inner}[2]{\langle}{\rangle}{#1, #2}`
- **Inline:** $\DeclarePairedDelimitersX{\inner}[2]{\langle}{\rangle}{#1, #2}$
- **Block:**

  ```math
  \DeclarePairedDelimitersX{\inner}[2]{\langle}{\rangle}{#1, #2}
  ```

### `\DeclarePairedDelimitersXPP`

Extended paired delimiter declaration with Pre-code and Post-code: adds arbitrary content before and after the delimiter pair in addition to the body.

- **Literal:** `\DeclarePairedDelimitersXPP{\set}[1]{}{\{}{\}}{}{#1}`
- **Inline:** $\DeclarePairedDelimitersXPP{\set}[1]{}{\{}{\}}{}{#1}$
- **Block:**

  ```math
  \DeclarePairedDelimitersXPP{\set}[1]{}{\{}{\}}{}{#1}
  ```

### `\Eqcolon`

Produces an equals-double-colon relation symbol (=::).

- **Literal:** `5 \Eqcolon x`
- **Inline:** $5 \Eqcolon x$
- **Block:**

  ```math
  5 \Eqcolon x
  ```

### `\Eqqcolon`

Produces a double-equals-double-colon relation symbol.

- **Literal:** `5 \Eqqcolon x`
- **Inline:** $5 \Eqqcolon x$
- **Block:**

  ```math
  5 \Eqqcolon x
  ```

### `\MTFlushSpaceAbove`

Removes vertical space above a display math environment, used to tighten spacing.

- **Literal:** `\begin{align} \MTFlushSpaceAbove a &= b \end{align}`
- **Inline:** $\begin{align} \MTFlushSpaceAbove a &= b \end{align}$
- **Block:**

  ```math
  \begin{align} \MTFlushSpaceAbove a &= b \end{align}
  ```

### `\MTFlushSpaceBelow`

Removes vertical space below a display math environment, used to tighten spacing.

- **Literal:** `\begin{align} a &= b \\ \MTFlushSpaceBelow \end{align}`
- **Inline:** $\begin{align} a &= b \\ \MTFlushSpaceBelow \end{align}$
- **Block:**

  ```math
  \begin{align} a &= b \\ \MTFlushSpaceBelow \end{align}
  ```

### `\MTThinColon`

Produces a colon with reduced (thin) spacing, used internally by mathtools colon relation commands.

- **Literal:** `\MTThinColon`
- **Inline:** $\MTThinColon$
- **Block:**

  ```math
  \MTThinColon
  ```

### `\MakeAboxedCommand`

Creates a new \Aboxed-like command that boxes alignment-spanning content using a custom box command.

- **Literal:** `\MakeAboxedCommand{\Afbox}{\fbox}`
- **Inline:** $\MakeAboxedCommand{\Afbox}{\fbox}$
- **Block:**

  ```math
  \MakeAboxedCommand{\Afbox}{\fbox}
  ```

### `\MoveEqLeft`

Moves the first line of a multi-line equation to the left by inserting a negative space, used in aligned environments to shift the first term.

- **Literal:** `\begin{aligned} \MoveEqLeft a + b + c \\ &= d + e \end{aligned}`
- **Inline:** $\begin{aligned} \MoveEqLeft a + b + c \\ &= d + e \end{aligned}$
- **Block:**

  ```math
  \begin{aligned} \MoveEqLeft a + b + c \\ &= d + e \end{aligned}
  ```

### `\Simcolon`

Double tilde followed by a colon, forming a relation symbol (capital variant of \simcolon).

- **Literal:** `f \Simcolon A \to B`
- **Inline:** $f \Simcolon A \to B$
- **Block:**

  ```math
  f \Simcolon A \to B
  ```

### `\adjustlimits`

Adjusts the vertical alignment of subscript limits on two consecutive operators so they are aligned with each other.

- **Literal:** `\adjustlimits\sup_{a \in A} \inf_{b \in B} d(a,b)`
- **Inline:** $\adjustlimits\sup_{a \in A} \inf_{b \in B} d(a,b)$
- **Block:**

  ```math
  \adjustlimits\sup_{a \in A} \inf_{b \in B} d(a,b)
  ```

### `\approxcolon`

Produces a relation symbol combining a colon with an approximation sign (colon followed by approximately-equal).

- **Literal:** `a \approxcolon b`
- **Inline:** $a \approxcolon b$
- **Block:**

  ```math
  a \approxcolon b
  ```

### `\bigtimes`

A large version of the times (multiplication/Cartesian product) operator for use in display math, analogous to \bigcup or \bigcap.

- **Literal:** `\bigtimes_{k=1}^{n} X_k`
- **Inline:** $\bigtimes_{k=1}^{n} X_k$
- **Block:**

  ```math
  \bigtimes_{k=1}^{n} X_k
  ```

### `\clap`

Centers its argument in zero horizontal width, allowing content to overlap equally to the left and right (horizontal centering with zero width).

- **Literal:** `\clap{=}`
- **Inline:** $\clap{=}$
- **Block:**

  ```math
  \clap{=}
  ```

### `\colonapprox`

Produces a relation symbol: a single colon followed by an approximation sign (equivalent to \approxcolon but may differ in spacing).

- **Literal:** `a \colonapprox b`
- **Inline:** $a \colonapprox b$
- **Block:**

  ```math
  a \colonapprox b
  ```

### `\colondash`

Produces a relation symbol combining a colon with a dash (minus sign).

- **Literal:** `a \colondash b`
- **Inline:** $a \colondash b$
- **Block:**

  ```math
  a \colondash b
  ```

### `\coloneq`

Produces a colon-equals relation symbol (:=), meaning 'is defined as'. As of mathtools 2022+, equivalent to \coloneqq.

- **Literal:** `x \coloneq 5`
- **Inline:** $x \coloneq 5$
- **Block:**

  ```math
  x \coloneq 5
  ```

### `\coloneqq`

Produces a colon-double-equals relation symbol (:=), meaning 'is defined as'.

- **Literal:** `x \coloneqq 5`
- **Inline:** $x \coloneqq 5$
- **Block:**

  ```math
  x \coloneqq 5
  ```

### `\colonsim`

Produces a relation symbol combining a colon with a tilde/similarity sign.

- **Literal:** `a \colonsim b`
- **Inline:** $a \colonsim b$
- **Block:**

  ```math
  a \colonsim b
  ```

### `\cramped`

Forces cramped math style on its argument, which tightens superscript and exponent positioning as if the expression were in a subscript or radical.

- **Literal:** `\cramped{x^{2^n}}`
- **Inline:** $\cramped{x^{2^n}}$
- **Block:**

  ```math
  \cramped{x^{2^n}}
  ```

### `\crampedclap`

Applies \clap (zero-width centering overlap) in cramped math style.

- **Literal:** `\crampedclap{x}`
- **Inline:** $\crampedclap{x}$
- **Block:**

  ```math
  \crampedclap{x}
  ```

### `\crampedllap`

Applies \llap (zero-width left overlap) in cramped math style.

- **Literal:** `\crampedllap{x}`
- **Inline:** $\crampedllap{x}$
- **Block:**

  ```math
  \crampedllap{x}
  ```

### `\crampedrlap`

Applies \rlap (zero-width right overlap) in cramped math style.

- **Literal:** `\crampedrlap{x}`
- **Inline:** $\crampedrlap{x}$
- **Block:**

  ```math
  \crampedrlap{x}
  ```

### `\crampedsubstack`

Like \substack but renders the stacked content in cramped style, reducing the height of exponents within the stack.

- **Literal:** `\sum_{\crampedsubstack{a^2 < b \\ b > 0}} f(a,b)`
- **Inline:** $\sum_{\crampedsubstack{a^2 < b \\ b > 0}} f(a,b)$
- **Block:**

  ```math
  \sum_{\crampedsubstack{a^2 < b \\ b > 0}} f(a,b)
  ```

### `\dashcolon`

Produces a relation symbol combining a dash (minus sign) with a colon.

- **Literal:** `a \dashcolon b`
- **Inline:** $a \dashcolon b$
- **Block:**

  ```math
  a \dashcolon b
  ```

### `\dblcolon`

Produces a double colon symbol (::) as a math relation.

- **Literal:** `a \dblcolon b`
- **Inline:** $a \dblcolon b$
- **Block:**

  ```math
  a \dblcolon b
  ```

### `\eqcolon`

Produces an equals-colon relation symbol (=:), the reverse of \coloneq.

- **Literal:** `5 \eqcolon x`
- **Inline:** $5 \eqcolon x$
- **Block:**

  ```math
  5 \eqcolon x
  ```

### `\eqqcolon`

Produces a double-equals-colon relation symbol, the reverse of \coloneqq.

- **Literal:** `5 \eqqcolon x`
- **Inline:** $5 \eqqcolon x$
- **Block:**

  ```math
  5 \eqqcolon x
  ```

### `\lparen`

A named command for the left parenthesis delimiter, for use in delimiter-declaration macros like \DeclarePairedDelimiter.

- **Literal:** `\lparen x + y \rparen`
- **Inline:** $\lparen x + y \rparen$
- **Block:**

  ```math
  \lparen x + y \rparen
  ```

### `\mathclap`

Centers its argument in zero horizontal width in math mode, reducing unwanted space around elements like wide subscripts on operators.

- **Literal:** `\sum_{\mathclap{1 \le i, j \le n}} a_{ij}`
- **Inline:** $\sum_{\mathclap{1 \le i, j \le n}} a_{ij}$
- **Block:**

  ```math
  \sum_{\mathclap{1 \le i, j \le n}} a_{ij}
  ```

### `\mathllap`

Typesets its argument in math mode without occupying horizontal space, with the content protruding to the left.

- **Literal:** `\mathllap{=}`
- **Inline:** $\mathllap{=}$
- **Block:**

  ```math
  \mathllap{=}
  ```

### `\mathmakebox`

Creates a fixed-width math box with optional width and alignment position arguments.

- **Literal:** `\mathmakebox[2cm][c]{x+y}`
- **Inline:** $\mathmakebox[2cm][c]{x+y}$
- **Block:**

  ```math
  \mathmakebox[2cm][c]{x+y}
  ```

### `\mathmbox`

Creates a math-mode box that switches to text mode for its content, analogous to \mbox.

- **Literal:** `\mathmbox{text}`
- **Inline:** $\mathmbox{text}$
- **Block:**

  ```math
  \mathmbox{text}
  ```

### `\mathrlap`

Typesets its argument in math mode without occupying horizontal space, with the content protruding to the right.

- **Literal:** `\mathrlap{\;/}=`
- **Inline:** $\mathrlap{\;/}=$
- **Block:**

  ```math
  \mathrlap{\;/}=
  ```

### `\mathtoolsset`

Sets global options for the mathtools package using a key-value list.

- **Literal:** `\mathtoolsset{centercolon=true}`
- **Inline:** $\mathtoolsset{centercolon=true}$
- **Block:**

  ```math
  \mathtoolsset{centercolon=true}
  ```

### `\ndownarrow`

Negated downward arrow symbol.

- **Literal:** `\ndownarrow`
- **Inline:** $\ndownarrow$
- **Block:**

  ```math
  \ndownarrow
  ```

### `\newtagform`

Defines a new equation tag format with a name and surrounding delimiters (and optional inner formatting command).

- **Literal:** `\newtagform{brackets}{[}{]}`
- **Inline:** $\newtagform{brackets}{[}{]}$
- **Block:**

  ```math
  \newtagform{brackets}{[}{]}
  ```

### `\nuparrow`

Negated upward arrow symbol.

- **Literal:** `\nuparrow`
- **Inline:** $\nuparrow$
- **Block:**

  ```math
  \nuparrow
  ```

### `\ordinarycolon`

Produces a colon with ordinary (punctuation) spacing, as opposed to the relation spacing that mathtools may apply to colons.

- **Literal:** `f\ordinarycolon A \to B`
- **Inline:** $f\ordinarycolon A \to B$
- **Block:**

  ```math
  f\ordinarycolon A \to B
  ```

### `\overbracket`

Places a square bracket above a math expression, similar to \overbrace but with a square bracket shape. Optional arguments control rule thickness and bracket height.

- **Literal:** `\overbracket{a+b+c}^{\text{sum}}`
- **Inline:** $\overbracket{a+b+c}^{\text{sum}}$
- **Block:**

  ```math
  \overbracket{a+b+c}^{\text{sum}}
  ```

### `\prescript`

Places superscripts and subscripts before a math atom (pre-scripts), useful for isotope notation in chemistry.

- **Literal:** `\prescript{238}{92}{\mathbf{U}}`
- **Inline:** $\prescript{238}{92}{\mathbf{U}}$
- **Block:**

  ```math
  \prescript{238}{92}{\mathbf{U}}
  ```

### `\refeq`

Produces a reference to an equation tag, similar to \eqref but formatted using the current tag form.

- **Literal:** `\refeq{eq:main}`
- **Inline:** $\refeq{eq:main}$
- **Block:**

  ```math
  \refeq{eq:main}
  ```

### `\renewtagform`

Redefines an existing equation tag format created by \newtagform.

- **Literal:** `\renewtagform{brackets}[\textit]{[}{]}`
- **Inline:** $\renewtagform{brackets}[\textit]{[}{]}$
- **Block:**

  ```math
  \renewtagform{brackets}[\textit]{[}{]}
  ```

### `\rparen`

Right parenthesis delimiter, provided for symmetry with \lparen.

- **Literal:** `\left\lparen x \right\rparen`
- **Inline:** $\left\lparen x \right\rparen$
- **Block:**

  ```math
  \left\lparen x \right\rparen
  ```

### `\shortvdotswithin`

Produces a short column of vertical dots aligned within an alignment environment, shorter than \vdotswithin.

- **Literal:** `\shortvdotswithin{=}`
- **Inline:** $\shortvdotswithin{=}$
- **Block:**

  ```math
  \shortvdotswithin{=}
  ```

### `\simcolon`

Tilde (similar-to) followed by a colon, forming a relation symbol.

- **Literal:** `f \simcolon A \to B`
- **Inline:** $f \simcolon A \to B$
- **Block:**

  ```math
  f \simcolon A \to B
  ```

### `\splitdfrac`

Splits a fraction numerator or denominator across two lines in display style, stacking the two parts.

- **Literal:** `\frac{\splitdfrac{a + b}{+ c + d}}{e}`
- **Inline:** $\frac{\splitdfrac{a + b}{+ c + d}}{e}$
- **Block:**

  ```math
  \frac{\splitdfrac{a + b}{+ c + d}}{e}
  ```

### `\splitfrac`

Splits a fraction numerator or denominator across two lines (inline style), stacking the two parts.

- **Literal:** `\frac{\splitfrac{a + b}{+ c + d}}{e}`
- **Inline:** $\frac{\splitfrac{a + b}{+ c + d}}{e}$
- **Block:**

  ```math
  \frac{\splitfrac{a + b}{+ c + d}}{e}
  ```

### `\textclap`

Typesets its argument in text mode without occupying horizontal space, with content centered (protruding equally on both sides).

- **Literal:** `\textclap{centered}`
- **Inline:** $\textclap{centered}$
- **Block:**

  ```math
  \textclap{centered}
  ```

### `\textllap`

Typesets its argument in text mode without occupying horizontal space, with content protruding to the left.

- **Literal:** `\textllap{left}`
- **Inline:** $\textllap{left}$
- **Block:**

  ```math
  \textllap{left}
  ```

### `\textrlap`

Typesets its argument in text mode without occupying horizontal space, with content protruding to the right.

- **Literal:** `\textrlap{right}`
- **Inline:** $\textrlap{right}$
- **Block:**

  ```math
  \textrlap{right}
  ```

### `\underbracket`

Places a square bracket below a math expression, similar to \underbrace but with a square bracket shape. Optional arguments control rule thickness and bracket height.

- **Literal:** `\underbracket{a+b+c}_{\text{sum}}`
- **Inline:** $\underbracket{a+b+c}_{\text{sum}}$
- **Block:**

  ```math
  \underbracket{a+b+c}_{\text{sum}}
  ```

### `\usetagform`

Activates a previously defined equation tag form for subsequent numbered equations.

- **Literal:** `\usetagform{brackets}`
- **Inline:** $\usetagform{brackets}$
- **Block:**

  ```math
  \usetagform{brackets}
  ```

### `\vcentercolon`

Produces a colon vertically centered on the math axis, used in relation-colon compounds.

- **Literal:** `A \vcentercolon= B`
- **Inline:** $A \vcentercolon= B$
- **Block:**

  ```math
  A \vcentercolon= B
  ```

### `\vdotswithin`

Produces a column of vertical dots aligned with a specified symbol in an alignment environment.

- **Literal:** `\vdotswithin{=}`
- **Inline:** $\vdotswithin{=}$
- **Block:**

  ```math
  \vdotswithin{=}
  ```

### `\xLeftarrow`

Extensible double-line left arrow (Leftarrow) that stretches to fit labels.

- **Literal:** `A \xLeftarrow{implies} B`
- **Inline:** $A \xLeftarrow{implies} B$
- **Block:**

  ```math
  A \xLeftarrow{implies} B
  ```

### `\xLeftrightarrow`

Extensible double-line bidirectional arrow (Leftrightarrow) that stretches to fit labels.

- **Literal:** `A \xLeftrightarrow{\text{iff}} B`
- **Inline:** $A \xLeftrightarrow{\text{iff}} B$
- **Block:**

  ```math
  A \xLeftrightarrow{\text{iff}} B
  ```

### `\xLongleftarrow`

Extensible long double left arrow (based on \Longleftarrow) with optional text below and required text above. Grows to accommodate the label.

- **Literal:** `A \xLongleftarrow[b]{a} B`
- **Inline:** $A \xLongleftarrow[b]{a} B$
- **Block:**

  ```math
  A \xLongleftarrow[b]{a} B
  ```

### `\xLongrightarrow`

Extensible long double right arrow (based on \Longrightarrow) with optional text below and required text above. Grows to accommodate the label.

- **Literal:** `A \xLongrightarrow[b]{a} B`
- **Inline:** $A \xLongrightarrow[b]{a} B$
- **Block:**

  ```math
  A \xLongrightarrow[b]{a} B
  ```

### `\xRightarrow`

Extensible double right arrow (based on \Rightarrow) with optional text below and required text above. Grows to accommodate the label.

- **Literal:** `A \xRightarrow[below]{above} B`
- **Inline:** $A \xRightarrow[below]{above} B$
- **Block:**

  ```math
  A \xRightarrow[below]{above} B
  ```

### `\xhookleftarrow`

Extensible left arrow with a hook at the end, optionally labeled above and below.

- **Literal:** `A \xhookleftarrow{f} B`
- **Inline:** $A \xhookleftarrow{f} B$
- **Block:**

  ```math
  A \xhookleftarrow{f} B
  ```

### `\xhookrightarrow`

Extensible right arrow with a hook at the end, optionally labeled above and below.

- **Literal:** `A \xhookrightarrow{f} B`
- **Inline:** $A \xhookrightarrow{f} B$
- **Block:**

  ```math
  A \xhookrightarrow{f} B
  ```

### `\xleftharpoondown`

Extensible left harpoon with barb pointing down, stretches to fit labels.

- **Literal:** `A \xleftharpoondown{f} B`
- **Inline:** $A \xleftharpoondown{f} B$
- **Block:**

  ```math
  A \xleftharpoondown{f} B
  ```

### `\xleftharpoonup`

Extensible left harpoon with barb pointing up, stretches to fit labels.

- **Literal:** `A \xleftharpoonup{f} B`
- **Inline:** $A \xleftharpoonup{f} B$
- **Block:**

  ```math
  A \xleftharpoonup{f} B
  ```

### `\xleftrightarrow`

Extensible bidirectional arrow (left-right) that stretches to fit labels.

- **Literal:** `A \xleftrightarrow{\text{equiv}} B`
- **Inline:** $A \xleftrightarrow{\text{equiv}} B$
- **Block:**

  ```math
  A \xleftrightarrow{\text{equiv}} B
  ```

### `\xleftrightharpoons`

Extensible pair of opposing harpoons (one pointing left, one pointing right) on two levels, used in equilibrium notation.

- **Literal:** `A \xleftrightharpoons{k} B`
- **Inline:** $A \xleftrightharpoons{k} B$
- **Block:**

  ```math
  A \xleftrightharpoons{k} B
  ```

### `\xlongleftarrow`

Extensible long left arrow that stretches to accommodate labels above and below.

- **Literal:** `A \xlongleftarrow{f} B`
- **Inline:** $A \xlongleftarrow{f} B$
- **Block:**

  ```math
  A \xlongleftarrow{f} B
  ```

### `\xlongrightarrow`

Extensible long single right arrow (based on \longrightarrow) with optional text below and required text above. Grows to accommodate the label.

- **Literal:** `A \xlongrightarrow[b]{a} B`
- **Inline:** $A \xlongrightarrow[b]{a} B$
- **Block:**

  ```math
  A \xlongrightarrow[b]{a} B
  ```

### `\xmathstrut`

Extended math strut with adjustable height. Creates an invisible box with specified enlargement factor applied to the standard \mathstrut. \xmathstrut{0} is equivalent to \mathstrut.

- **Literal:** `\frac{\xmathstrut{0.25} a}{b}`
- **Inline:** $\frac{\xmathstrut{0.25} a}{b}$
- **Block:**

  ```math
  \frac{\xmathstrut{0.25} a}{b}
  ```

### `\xrightharpoondown`

Extensible right harpoon pointing down (based on \rightharpoondown) with optional text below and required text above.

- **Literal:** `A \xrightharpoondown[below]{above} B`
- **Inline:** $A \xrightharpoondown[below]{above} B$
- **Block:**

  ```math
  A \xrightharpoondown[below]{above} B
  ```

### `\xrightharpoonup`

Extensible right harpoon pointing up (based on \rightharpoonup) with optional text below and required text above.

- **Literal:** `A \xrightharpoonup[below]{above} B`
- **Inline:** $A \xrightharpoonup[below]{above} B$
- **Block:**

  ```math
  A \xrightharpoonup[below]{above} B
  ```

### `\xrightleftharpoons`

Extensible right-over-left harpoon pair (based on \rightleftharpoons) with optional text below and required text above. Commonly used for equilibrium reactions.

- **Literal:** `A \xrightleftharpoons[below]{above} B`
- **Inline:** $A \xrightleftharpoons[below]{above} B$
- **Block:**

  ```math
  A \xrightleftharpoons[below]{above} B
  ```

### `bmatrix*`

Starred variant of the amsmath bmatrix environment (square bracket delimiters). Accepts an optional column alignment argument, unlike the standard bmatrix which always centers columns.

- **Literal:** `\begin{bmatrix*}[r] -1 & 3 \\ 2 & -4 \end{bmatrix*}`
- **Inline:** $\begin{bmatrix*}[r] -1 & 3 \\ 2 & -4 \end{bmatrix*}$
- **Block:**

  ```math
  \begin{bmatrix*}[r] -1 & 3 \\ 2 & -4 \end{bmatrix*}
  ```

### `bsmallmatrix`

Small inline matrix with square bracket delimiters, analogous to the amsmath smallmatrix but with auto-scaling bracket fences. Used for inline matrix expressions.

- **Literal:** `\begin{bsmallmatrix} a & b \\ c & d \end{bsmallmatrix}`
- **Inline:** $\begin{bsmallmatrix} a & b \\ c & d \end{bsmallmatrix}$
- **Block:**

  ```math
  \begin{bsmallmatrix} a & b \\ c & d \end{bsmallmatrix}
  ```

### `bsmallmatrix*`

Starred variant of bsmallmatrix (small inline square bracket matrix). Accepts an explicit column alignment argument.

- **Literal:** `\begin{bsmallmatrix*}[r] a & -b \\ -c & d \end{bsmallmatrix*}`
- **Inline:** $\begin{bsmallmatrix*}[r] a & -b \\ -c & d \end{bsmallmatrix*}$
- **Block:**

  ```math
  \begin{bsmallmatrix*}[r] a & -b \\ -c & d \end{bsmallmatrix*}
  ```

### `cases*`

Starred variant of the amsmath cases environment. Sets the second column (the condition/description) in normal roman text mode rather than math mode, making it easier to write textual conditions.

- **Literal:** `f(x) = \begin{cases*} x^2 & if $x > 0$ \\ 0 & otherwise \end{cases*}`
- **Inline:** $f(x) = \begin{cases*} x^2 & if $x > 0$ \\ 0 & otherwise \end{cases*}$
- **Block:**

  ```math
  f(x) = \begin{cases*} x^2 & if $x > 0$ \\ 0 & otherwise \end{cases*}
  ```

### `crampedsubarray`

A version of the amsmath subarray environment that preserves the cramped style, which operators normally apply to subscripts and superscripts. Prevents spurious style changes when using subarray in subscripts.

- **Literal:** `\sum_{\begin{crampedsubarray}{c} i=1 \\ j=1 \end{crampedsubarray}}^{n} a_{ij}`
- **Inline:** $\sum_{\begin{crampedsubarray}{c} i=1 \\ j=1 \end{crampedsubarray}}^{n} a_{ij}$
- **Block:**

  ```math
  \sum_{\begin{crampedsubarray}{c} i=1 \\ j=1 \end{crampedsubarray}}^{n} a_{ij}
  ```

### `dcases`

Display-style cases environment. Like the amsmath cases environment but with rows set in display math style rather than text style, giving larger fractions and integrals in each row.

- **Literal:** `f(x) = \begin{dcases} \int_0^x t\,dt & x > 0 \\ 0 & x \leq 0 \end{dcases}`
- **Inline:** $f(x) = \begin{dcases} \int_0^x t\,dt & x > 0 \\ 0 & x \leq 0 \end{dcases}$
- **Block:**

  ```math
  f(x) = \begin{dcases} \int_0^x t\,dt & x > 0 \\ 0 & x \leq 0 \end{dcases}
  ```

### `dcases*`

Display-style cases environment with the second column in roman text mode. Rows in the first column are set in display math style; second column is text mode.

- **Literal:** `f(x) = \begin{dcases*} \int_0^x t\,dt & if $x > 0$ \\ 0 & otherwise \end{dcases*}`
- **Inline:** $f(x) = \begin{dcases*} \int_0^x t\,dt & if $x > 0$ \\ 0 & otherwise \end{dcases*}$
- **Block:**

  ```math
  f(x) = \begin{dcases*} \int_0^x t\,dt & if $x > 0$ \\ 0 & otherwise \end{dcases*}
  ```

### `drcases`

Display-style right-cases environment. Like dcases but with the brace on the right side of the content instead of the left. Both columns are in display math mode.

- **Literal:** `\begin{drcases} x^2 & x > 0 \\ 0 & x \leq 0 \end{drcases} = f(x)`
- **Inline:** $\begin{drcases} x^2 & x > 0 \\ 0 & x \leq 0 \end{drcases} = f(x)$
- **Block:**

  ```math
  \begin{drcases} x^2 & x > 0 \\ 0 & x \leq 0 \end{drcases} = f(x)
  ```

### `drcases*`

Display-style right-cases environment with the second column in text mode. Brace appears on the right; first column is display math, second column is roman text.

- **Literal:** `\begin{drcases*} x^2 & if $x > 0$ \\ 0 & otherwise \end{drcases*} = f(x)`
- **Inline:** $\begin{drcases*} x^2 & if $x > 0$ \\ 0 & otherwise \end{drcases*} = f(x)$
- **Block:**

  ```math
  \begin{drcases*} x^2 & if $x > 0$ \\ 0 & otherwise \end{drcases*} = f(x)
  ```

### `lgathered`

Variant of the amsmath gathered environment that flushes its contents to the left instead of centering them. Accepts an optional vertical position argument.

- **Literal:** `\begin{equation} \begin{lgathered} x=1,\quad x+1=2 \\ y=2 \end{lgathered} \end{equation}`
- **Inline:** $\begin{equation} \begin{lgathered} x=1,\quad x+1=2 \\ y=2 \end{lgathered} \end{equation}$
- **Block:**

  ```math
  \begin{equation} \begin{lgathered} x=1,\quad x+1=2 \\ y=2 \end{lgathered} \end{equation}
  ```

### `matrix*`

Starred variant of the amsmath matrix environment (no delimiters). Accepts an optional column alignment argument, unlike the standard matrix which always centers columns.

- **Literal:** `\begin{matrix*}[r] -1 & 3 \\ 2 & -4 \end{matrix*}`
- **Inline:** $\begin{matrix*}[r] -1 & 3 \\ 2 & -4 \end{matrix*}$
- **Block:**

  ```math
  \begin{matrix*}[r] -1 & 3 \\ 2 & -4 \end{matrix*}
  ```

### `multlined`

Inner environment for multiline formulas within a display environment. The first line is flush left and the last line is flush right, with optional width and position arguments. Supports \shoveleft and \shoveright for individual line alignment.

- **Literal:** `\begin{multlined} a + b + c \\ + d + e = f \end{multlined}`
- **Inline:** $\begin{multlined} a + b + c \\ + d + e = f \end{multlined}$
- **Block:**

  ```math
  \begin{multlined} a + b + c \\ + d + e = f \end{multlined}
  ```

### `pmatrix*`

Starred variant of the amsmath pmatrix environment (parenthesis delimiters). Accepts an optional column alignment argument, unlike the standard pmatrix which always centers columns.

- **Literal:** `\begin{pmatrix*}[r] -1 & 3 \\ 2 & -4 \end{pmatrix*}`
- **Inline:** $\begin{pmatrix*}[r] -1 & 3 \\ 2 & -4 \end{pmatrix*}$
- **Block:**

  ```math
  \begin{pmatrix*}[r] -1 & 3 \\ 2 & -4 \end{pmatrix*}
  ```

### `psmallmatrix`

Small inline matrix with parenthesis delimiters, analogous to amsmath smallmatrix but with auto-scaling parenthesis fences. Used for inline matrix expressions.

- **Literal:** `\begin{psmallmatrix} a & b \\ c & d \end{psmallmatrix}`
- **Inline:** $\begin{psmallmatrix} a & b \\ c & d \end{psmallmatrix}$
- **Block:**

  ```math
  \begin{psmallmatrix} a & b \\ c & d \end{psmallmatrix}
  ```

### `psmallmatrix*`

Starred variant of psmallmatrix (small inline parenthesis matrix). Accepts an explicit column alignment argument.

- **Literal:** `\begin{psmallmatrix*}[r] a & -b \\ -c & d \end{psmallmatrix*}`
- **Inline:** $\begin{psmallmatrix*}[r] a & -b \\ -c & d \end{psmallmatrix*}$
- **Block:**

  ```math
  \begin{psmallmatrix*}[r] a & -b \\ -c & d \end{psmallmatrix*}
  ```

### `rcases`

Cases environment with the brace on the right side rather than the left. Useful for showing a set of conditions that together produce a result. Both columns are in math mode.

- **Literal:** `\begin{rcases} x^2 & x > 0 \\ 0 & x \leq 0 \end{rcases} = f(x)`
- **Inline:** $\begin{rcases} x^2 & x > 0 \\ 0 & x \leq 0 \end{rcases} = f(x)$
- **Block:**

  ```math
  \begin{rcases} x^2 & x > 0 \\ 0 & x \leq 0 \end{rcases} = f(x)
  ```

### `rcases*`

Starred variant of rcases. Like rcases but with the second column set in roman text mode rather than math mode.

- **Literal:** `\begin{rcases*} x^2 & for $x > 0$ \\ 0 & else \end{rcases*} = f(x)`
- **Inline:** $\begin{rcases*} x^2 & for $x > 0$ \\ 0 & else \end{rcases*} = f(x)$
- **Block:**

  ```math
  \begin{rcases*} x^2 & for $x > 0$ \\ 0 & else \end{rcases*} = f(x)
  ```

### `rgathered`

Variant of the amsmath gathered environment that flushes its contents to the right instead of centering them. Accepts an optional vertical position argument.

- **Literal:** `\begin{equation} \begin{rgathered} x=1,\quad x+1=2 \\ y=2 \end{rgathered} \end{equation}`
- **Inline:** $\begin{equation} \begin{rgathered} x=1,\quad x+1=2 \\ y=2 \end{rgathered} \end{equation}$
- **Block:**

  ```math
  \begin{equation} \begin{rgathered} x=1,\quad x+1=2 \\ y=2 \end{rgathered} \end{equation}
  ```

### `smallmatrix*`

Starred variant of the amsmath smallmatrix environment (no delimiters, inline size). Accepts an optional column alignment argument.

- **Literal:** `\begin{smallmatrix*}[r] -1 & 3 \\ 2 & -4 \end{smallmatrix*}`
- **Inline:** $\begin{smallmatrix*}[r] -1 & 3 \\ 2 & -4 \end{smallmatrix*}$
- **Block:**

  ```math
  \begin{smallmatrix*}[r] -1 & 3 \\ 2 & -4 \end{smallmatrix*}
  ```

### `spreadlines`

Environment that locally increases the line spacing between rows in a multiline math environment by setting the \jot dimension to the given value.

- **Literal:** `\begin{spreadlines}{20pt} \begin{gather} a=b \\ c=d \end{gather} \end{spreadlines}`
- **Inline:** $\begin{spreadlines}{20pt} \begin{gather} a=b \\ c=d \end{gather} \end{spreadlines}$
- **Block:**

  ```math
  \begin{spreadlines}{20pt} \begin{gather} a=b \\ c=d \end{gather} \end{spreadlines}
  ```

### `vmatrix*`

Starred variant of the amsmath vmatrix environment (single vertical bar delimiters). Accepts an optional column alignment argument.

- **Literal:** `\begin{vmatrix*}[r] -1 & 3 \\ 2 & -4 \end{vmatrix*}`
- **Inline:** $\begin{vmatrix*}[r] -1 & 3 \\ 2 & -4 \end{vmatrix*}$
- **Block:**

  ```math
  \begin{vmatrix*}[r] -1 & 3 \\ 2 & -4 \end{vmatrix*}
  ```

### `vsmallmatrix`

Small inline matrix with single vertical bar delimiters, analogous to amsmath smallmatrix but with auto-scaling vertical bar fences.

- **Literal:** `\begin{vsmallmatrix} a & b \\ c & d \end{vsmallmatrix}`
- **Inline:** $\begin{vsmallmatrix} a & b \\ c & d \end{vsmallmatrix}$
- **Block:**

  ```math
  \begin{vsmallmatrix} a & b \\ c & d \end{vsmallmatrix}
  ```

### `vsmallmatrix*`

Starred variant of vsmallmatrix (small inline single vertical bar matrix). Accepts an explicit column alignment argument.

- **Literal:** `\begin{vsmallmatrix*}[r] a & -b \\ -c & d \end{vsmallmatrix*}`
- **Inline:** $\begin{vsmallmatrix*}[r] a & -b \\ -c & d \end{vsmallmatrix*}$
- **Block:**

  ```math
  \begin{vsmallmatrix*}[r] a & -b \\ -c & d \end{vsmallmatrix*}
  ```

## textcomp

### `\textacutedbl`

Double acute accent character (˝, U+02DD).

- **Literal:** `\textacutedbl`
- **Inline:** $\textacutedbl$
- **Block:**

  ```math
  \textacutedbl
  ```

### `\textasciiacute`

ASCII acute accent character (´, U+00B4).

- **Literal:** `\textasciiacute`
- **Inline:** $\textasciiacute$
- **Block:**

  ```math
  \textasciiacute
  ```

### `\textasciibreve`

ASCII breve accent character (˘, U+02D8).

- **Literal:** `\textasciibreve`
- **Inline:** $\textasciibreve$
- **Block:**

  ```math
  \textasciibreve
  ```

### `\textasciicaron`

ASCII caron (hacek) accent character (ˇ, U+02C7).

- **Literal:** `\textasciicaron`
- **Inline:** $\textasciicaron$
- **Block:**

  ```math
  \textasciicaron
  ```

### `\textasciicircum`

ASCII circumflex character (^, U+005E).

- **Literal:** `\textasciicircum`
- **Inline:** $\textasciicircum$
- **Block:**

  ```math
  \textasciicircum
  ```

### `\textasciidieresis`

ASCII dieresis (umlaut) character (¨, U+00A8).

- **Literal:** `\textasciidieresis`
- **Inline:** $\textasciidieresis$
- **Block:**

  ```math
  \textasciidieresis
  ```

### `\textasciimacron`

ASCII macron character (-, U+00AF).

- **Literal:** `\textasciimacron`
- **Inline:** $\textasciimacron$
- **Block:**

  ```math
  \textasciimacron
  ```

### `\textasciitilde`

ASCII tilde character (~, U+007E).

- **Literal:** `\textasciitilde`
- **Inline:** $\textasciitilde$
- **Block:**

  ```math
  \textasciitilde
  ```

### `\textasteriskcentered`

Centered asterisk character (*, U+002A).

- **Literal:** `\textasteriskcentered`
- **Inline:** $\textasteriskcentered$
- **Block:**

  ```math
  \textasteriskcentered
  ```

### `\textbackslash`

Backslash character (\, U+005C).

- **Literal:** `\textbackslash`
- **Inline:** $\textbackslash$
- **Block:**

  ```math
  \textbackslash
  ```

### `\textbaht`

Thai baht currency symbol (฿, U+0E3F).

- **Literal:** `\textbaht`
- **Inline:** $\textbaht$
- **Block:**

  ```math
  \textbaht
  ```

### `\textbar`

Vertical bar character (|, U+007C).

- **Literal:** `\textbar`
- **Inline:** $\textbar$
- **Block:**

  ```math
  \textbar
  ```

### `\textbardbl`

Double vertical bar character (||, U+2016).

- **Literal:** `\textbardbl`
- **Inline:** $\textbardbl$
- **Block:**

  ```math
  \textbardbl
  ```

### `\textbigcircle`

Large circle symbol (U+25EF).

- **Literal:** `\textbigcircle`
- **Inline:** $\textbigcircle$
- **Block:**

  ```math
  \textbigcircle
  ```

### `\textblank`

Blank/space indicator symbol (U+2422).

- **Literal:** `\textblank`
- **Inline:** $\textblank$
- **Block:**

  ```math
  \textblank
  ```

### `\textborn`

Birth/born symbol (typically an asterisk or star, U+002A).

- **Literal:** `\textborn`
- **Inline:** $\textborn$
- **Block:**

  ```math
  \textborn
  ```

### `\textbraceleft`

Left curly brace character ({, U+007B).

- **Literal:** `\textbraceleft`
- **Inline:** $\textbraceleft$
- **Block:**

  ```math
  \textbraceleft
  ```

### `\textbraceright`

Right curly brace character (}, U+007D).

- **Literal:** `\textbraceright`
- **Inline:** $\textbraceright$
- **Block:**

  ```math
  \textbraceright
  ```

### `\textbrokenbar`

Broken vertical bar character (|, U+00A6).

- **Literal:** `\textbrokenbar`
- **Inline:** $\textbrokenbar$
- **Block:**

  ```math
  \textbrokenbar
  ```

### `\textbullet`

Bullet point character (-, U+2022).

- **Literal:** `\textbullet`
- **Inline:** $\textbullet$
- **Block:**

  ```math
  \textbullet
  ```

### `\textcelsius`

Degree Celsius sign (U+2103).

- **Literal:** `\textcelsius`
- **Inline:** $\textcelsius$
- **Block:**

  ```math
  \textcelsius
  ```

### `\textcent`

Cent currency sign (U+00A2).

- **Literal:** `\textcent`
- **Inline:** $\textcent$
- **Block:**

  ```math
  \textcent
  ```

### `\textcentoldstyle`

Old-style cent sign.

- **Literal:** `\textcentoldstyle`
- **Inline:** $\textcentoldstyle$
- **Block:**

  ```math
  \textcentoldstyle
  ```

### `\textcircledP`

Sound recording copyright (phonogram) symbol (U+2117).

- **Literal:** `\textcircledP`
- **Inline:** $\textcircledP$
- **Block:**

  ```math
  \textcircledP
  ```

### `\textcolonmonetary`

Colon-monetary (Costa Rican colon) currency symbol (U+20A1).

- **Literal:** `\textcolonmonetary`
- **Inline:** $\textcolonmonetary$
- **Block:**

  ```math
  \textcolonmonetary
  ```

### `\textcompwordmark`

Composite word mark (zero-width non-joiner, U+200C).

- **Literal:** `\textcompwordmark`
- **Inline:** $\textcompwordmark$
- **Block:**

  ```math
  \textcompwordmark
  ```

### `\textcopyleft`

Copyleft symbol (mirror image of copyright symbol).

- **Literal:** `\textcopyleft`
- **Inline:** $\textcopyleft$
- **Block:**

  ```math
  \textcopyleft
  ```

### `\textcopyright`

Copyright symbol (U+00A9).

- **Literal:** `\textcopyright`
- **Inline:** $\textcopyright$
- **Block:**

  ```math
  \textcopyright
  ```

### `\textcurrency`

Generic currency sign (U+00A4).

- **Literal:** `\textcurrency`
- **Inline:** $\textcurrency$
- **Block:**

  ```math
  \textcurrency
  ```

### `\textdagger`

Dagger symbol (U+2020).

- **Literal:** `\textdagger`
- **Inline:** $\textdagger$
- **Block:**

  ```math
  \textdagger
  ```

### `\textdaggerdbl`

Double dagger symbol (U+2021).

- **Literal:** `\textdaggerdbl`
- **Inline:** $\textdaggerdbl$
- **Block:**

  ```math
  \textdaggerdbl
  ```

### `\textdegree`

Degree sign (U+00B0).

- **Literal:** `\textdegree`
- **Inline:** $\textdegree$
- **Block:**

  ```math
  \textdegree
  ```

### `\textdied`

Death/died symbol (cross or dagger, U+2020).

- **Literal:** `\textdied`
- **Inline:** $\textdied$
- **Block:**

  ```math
  \textdied
  ```

### `\textdiscount`

Discount/commercial minus sign (U+2052).

- **Literal:** `\textdiscount`
- **Inline:** $\textdiscount$
- **Block:**

  ```math
  \textdiscount
  ```

### `\textdiv`

Division sign (U+00F7).

- **Literal:** `\textdiv`
- **Inline:** $\textdiv$
- **Block:**

  ```math
  \textdiv
  ```

### `\textdivorced`

Divorced symbol (U+26AE).

- **Literal:** `\textdivorced`
- **Inline:** $\textdivorced$
- **Block:**

  ```math
  \textdivorced
  ```

### `\textdollar`

Dollar sign ($, U+0024).

- **Literal:** `\textdollar`
- **Inline:** $\textdollar$
- **Block:**

  ```math
  \textdollar
  ```

### `\textdollaroldstyle`

Old-style dollar sign.

- **Literal:** `\textdollaroldstyle`
- **Inline:** $\textdollaroldstyle$
- **Block:**

  ```math
  \textdollaroldstyle
  ```

### `\textdong`

Vietnamese dong currency symbol (U+20AB).

- **Literal:** `\textdong`
- **Inline:** $\textdong$
- **Block:**

  ```math
  \textdong
  ```

### `\textdownarrow`

Produces a downward arrow character (U+2193, ↓) in text mode.

- **Literal:** `\textdownarrow`
- **Inline:** $\textdownarrow$
- **Block:**

  ```math
  \textdownarrow
  ```

### `\texteightoldstyle`

Produces the digit 8 in oldstyle (text figures) form in text mode.

- **Literal:** `\texteightoldstyle`
- **Inline:** $\texteightoldstyle$
- **Block:**

  ```math
  \texteightoldstyle
  ```

### `\textellipsis`

Produces a text-mode ellipsis character (U+2026, ...) as a single Unicode character.

- **Literal:** `\textellipsis`
- **Inline:** $\textellipsis$
- **Block:**

  ```math
  \textellipsis
  ```

### `\textemdash`

Produces an em dash character (U+2014, -) in text mode.

- **Literal:** `\textemdash`
- **Inline:** $\textemdash$
- **Block:**

  ```math
  \textemdash
  ```

### `\textendash`

Produces an en dash character (U+2013, -) in text mode.

- **Literal:** `\textendash`
- **Inline:** $\textendash$
- **Block:**

  ```math
  \textendash
  ```

### `\textestimated`

Produces the estimated sign (U+212E, e-with-circle) used on consumer goods to indicate approximate net content.

- **Literal:** `\textestimated`
- **Inline:** $\textestimated$
- **Block:**

  ```math
  \textestimated
  ```

### `\texteuro`

Produces the euro currency sign (U+20AC, EUR) as supplied by the current text font.

- **Literal:** `\texteuro`
- **Inline:** $\texteuro$
- **Block:**

  ```math
  \texteuro
  ```

### `\textexclamdown`

Produces an inverted exclamation mark (U+00A1, i) used in Spanish and other languages.

- **Literal:** `\textexclamdown`
- **Inline:** $\textexclamdown$
- **Block:**

  ```math
  \textexclamdown
  ```

### `\textfiveoldstyle`

Produces the digit 5 in oldstyle (text figures) form in text mode.

- **Literal:** `\textfiveoldstyle`
- **Inline:** $\textfiveoldstyle$
- **Block:**

  ```math
  \textfiveoldstyle
  ```

### `\textflorin`

Produces the florin currency sign (U+0192, f with hook) used as Dutch guilder symbol and in typography.

- **Literal:** `\textflorin`
- **Inline:** $\textflorin$
- **Block:**

  ```math
  \textflorin
  ```

### `\textfouroldstyle`

Produces the digit 4 in oldstyle (text figures) form in text mode.

- **Literal:** `\textfouroldstyle`
- **Inline:** $\textfouroldstyle$
- **Block:**

  ```math
  \textfouroldstyle
  ```

### `\textfractionsolidus`

Produces the fraction slash (U+2044, solidus) used to build fraction-style text like 1/2.

- **Literal:** `1\textfractionsolidus 2`
- **Inline:** $1\textfractionsolidus 2$
- **Block:**

  ```math
  1\textfractionsolidus 2
  ```

### `\textgravedbl`

Produces a double grave accent (U+02F5) as a text-mode character.

- **Literal:** `\textgravedbl`
- **Inline:** $\textgravedbl$
- **Block:**

  ```math
  \textgravedbl
  ```

### `\textgreater`

Produces a greater-than sign (U+003E, >) in text mode without special LaTeX interpretation.

- **Literal:** `\textgreater`
- **Inline:** $\textgreater$
- **Block:**

  ```math
  \textgreater
  ```

### `\textguarani`

Produces the guarani currency sign (U+20B2, G with stroke) used in Paraguay.

- **Literal:** `\textguarani`
- **Inline:** $\textguarani$
- **Block:**

  ```math
  \textguarani
  ```

### `\textinterrobang`

Produces the interrobang (U+203D, ?!) which combines exclamation mark and question mark into a single glyph.

- **Literal:** `\textinterrobang`
- **Inline:** $\textinterrobang$
- **Block:**

  ```math
  \textinterrobang
  ```

### `\textinterrobangdown`

Produces an inverted interrobang (U+2E18, upside-down interrobang) used at the start of sentences in some languages.

- **Literal:** `\textinterrobangdown`
- **Inline:** $\textinterrobangdown$
- **Block:**

  ```math
  \textinterrobangdown
  ```

### `\textlangle`

Produces a left angle bracket (U+2329) in text mode.

- **Literal:** `\textlangle text\textrangle`
- **Inline:** $\textlangle text\textrangle$
- **Block:**

  ```math
  \textlangle text\textrangle
  ```

### `\textlbrackdbl`

Produces a left double square bracket (U+27E6, [[) in text mode.

- **Literal:** `\textlbrackdbl text\textrbrackdbl`
- **Inline:** $\textlbrackdbl text\textrbrackdbl$
- **Block:**

  ```math
  \textlbrackdbl text\textrbrackdbl
  ```

### `\textleftarrow`

Produces a leftward arrow character (U+2190, <-) in text mode.

- **Literal:** `\textleftarrow`
- **Inline:** $\textleftarrow$
- **Block:**

  ```math
  \textleftarrow
  ```

### `\textless`

Produces a less-than sign (U+003C, <) in text mode without special LaTeX interpretation.

- **Literal:** `\textless`
- **Inline:** $\textless$
- **Block:**

  ```math
  \textless
  ```

### `\textlira`

Produces the Turkish lira sign (U+20A4, L with double horizontal bar) as a currency symbol.

- **Literal:** `\textlira`
- **Inline:** $\textlira$
- **Block:**

  ```math
  \textlira
  ```

### `\textlnot`

Produces a logical not (negation) sign (U+00AC, ~) in text mode.

- **Literal:** `\textlnot`
- **Inline:** $\textlnot$
- **Block:**

  ```math
  \textlnot
  ```

### `\textlquill`

Produces a left quill bracket (U+2045, [!) in text mode.

- **Literal:** `\textlquill text\textrquill`
- **Inline:** $\textlquill text\textrquill$
- **Block:**

  ```math
  \textlquill text\textrquill
  ```

### `\textmarried`

Produces the married genealogical symbol (U+26AD) used in genealogy to denote a marriage.

- **Literal:** `\textmarried`
- **Inline:** $\textmarried$
- **Block:**

  ```math
  \textmarried
  ```

### `\textmho`

Produces the mho symbol (U+2127, inverted omega) representing the unit of electrical conductance (siemens).

- **Literal:** `\textmho`
- **Inline:** $\textmho$
- **Block:**

  ```math
  \textmho
  ```

### `\textminus`

Produces a minus sign (U+2212, -) in text mode, using the proper typographic minus rather than a hyphen.

- **Literal:** `\textminus`
- **Inline:** $\textminus$
- **Block:**

  ```math
  \textminus
  ```

### `\textmu`

Produces the micro sign (U+00B5, mu) used for SI unit prefixes in text mode.

- **Literal:** `\textmu m`
- **Inline:** $\textmu m$
- **Block:**

  ```math
  \textmu m
  ```

### `\textmusicalnote`

Produces a musical note character (U+266A, eighth note) in text mode.

- **Literal:** `\textmusicalnote`
- **Inline:** $\textmusicalnote$
- **Block:**

  ```math
  \textmusicalnote
  ```

### `\textnaira`

Produces the naira currency sign (U+20A6, N with double horizontal bar) used in Nigeria.

- **Literal:** `\textnaira`
- **Inline:** $\textnaira$
- **Block:**

  ```math
  \textnaira
  ```

### `\textnineoldstyle`

Produces the digit 9 in oldstyle (text figures) form in text mode.

- **Literal:** `\textnineoldstyle`
- **Inline:** $\textnineoldstyle$
- **Block:**

  ```math
  \textnineoldstyle
  ```

### `\textnumero`

Produces the numero sign (U+2116, No.) used to indicate ordinal number in several languages.

- **Literal:** `\textnumero 5`
- **Inline:** $\textnumero 5$
- **Block:**

  ```math
  \textnumero 5
  ```

### `\textohm`

Produces the ohm symbol (U+2126, omega) representing the unit of electrical resistance in text mode.

- **Literal:** `\textohm`
- **Inline:** $\textohm$
- **Block:**

  ```math
  \textohm
  ```

### `\textonehalf`

Produces the vulgar fraction one half (U+00BD, 1/2) as a precomposed Unicode character.

- **Literal:** `\textonehalf`
- **Inline:** $\textonehalf$
- **Block:**

  ```math
  \textonehalf
  ```

### `\textoneoldstyle`

Produces the digit 1 in oldstyle (text figures) form in text mode.

- **Literal:** `\textoneoldstyle`
- **Inline:** $\textoneoldstyle$
- **Block:**

  ```math
  \textoneoldstyle
  ```

### `\textonequarter`

Produces the vulgar fraction one quarter (U+00BC, 1/4) as a precomposed Unicode character.

- **Literal:** `\textonequarter`
- **Inline:** $\textonequarter$
- **Block:**

  ```math
  \textonequarter
  ```

### `\textonesuperior`

Produces the superscript digit one (U+00B9, 1 raised) as a precomposed Unicode character in text mode.

- **Literal:** `\textonesuperior`
- **Inline:** $\textonesuperior$
- **Block:**

  ```math
  \textonesuperior
  ```

### `\textopenbullet`

Produces an open (hollow) bullet circle (U+25E6) for use in lists or as a marker.

- **Literal:** `\textopenbullet`
- **Inline:** $\textopenbullet$
- **Block:**

  ```math
  \textopenbullet
  ```

### `\textordfeminine`

Produces the feminine ordinal indicator (U+00AA, a underlined) used in Spanish and other Romance languages.

- **Literal:** `\textordfeminine`
- **Inline:** $\textordfeminine$
- **Block:**

  ```math
  \textordfeminine
  ```

### `\textordmasculine`

Produces the masculine ordinal indicator symbol (U+00BA, degree-like superscript 'o' used in ordinals such as 1o in Spanish/Italian).

- **Literal:** `\textordmasculine`
- **Inline:** $\textordmasculine$
- **Block:**

  ```math
  \textordmasculine
  ```

### `\textparagraph`

Produces the paragraph symbol (U+00B6, pilcrow).

- **Literal:** `\textparagraph`
- **Inline:** $\textparagraph$
- **Block:**

  ```math
  \textparagraph
  ```

### `\textperiodcentered`

Produces a centered period (middle dot, U+00B7).

- **Literal:** `\textperiodcentered`
- **Inline:** $\textperiodcentered$
- **Block:**

  ```math
  \textperiodcentered
  ```

### `\textpertenthousand`

Produces the per ten thousand sign (U+2031, similar to per mille but with an extra zero).

- **Literal:** `\textpertenthousand`
- **Inline:** $\textpertenthousand$
- **Block:**

  ```math
  \textpertenthousand
  ```

### `\textperthousand`

Produces the per mille sign (U+2030, like a percent sign with an extra zero).

- **Literal:** `\textperthousand`
- **Inline:** $\textperthousand$
- **Block:**

  ```math
  \textperthousand
  ```

### `\textpeso`

Produces the Philippine peso currency symbol (U+20B1).

- **Literal:** `\textpeso`
- **Inline:** $\textpeso$
- **Block:**

  ```math
  \textpeso
  ```

### `\textpm`

Produces the plus-minus sign in text mode (U+00B1).

- **Literal:** `\textpm`
- **Inline:** $\textpm$
- **Block:**

  ```math
  \textpm
  ```

### `\textquestiondown`

Produces an inverted question mark (U+00BF), used as an opening question mark in Spanish.

- **Literal:** `\textquestiondown`
- **Inline:** $\textquestiondown$
- **Block:**

  ```math
  \textquestiondown
  ```

### `\textquotedblleft`

Produces a left double quotation mark (U+201C, opening curly double quote).

- **Literal:** `\textquotedblleft text\textquotedblright`
- **Inline:** $\textquotedblleft text\textquotedblright$
- **Block:**

  ```math
  \textquotedblleft text\textquotedblright
  ```

### `\textquotedblright`

Produces a right double quotation mark (U+201D, closing curly double quote).

- **Literal:** `\textquotedblleft text\textquotedblright`
- **Inline:** $\textquotedblleft text\textquotedblright$
- **Block:**

  ```math
  \textquotedblleft text\textquotedblright
  ```

### `\textquoteleft`

Produces a left single quotation mark (U+2018, opening curly single quote).

- **Literal:** `\textquoteleft text\textquoteright`
- **Inline:** $\textquoteleft text\textquoteright$
- **Block:**

  ```math
  \textquoteleft text\textquoteright
  ```

### `\textquoteright`

Produces a right single quotation mark (U+2019, closing curly single quote).

- **Literal:** `\textquoteleft text\textquoteright`
- **Inline:** $\textquoteleft text\textquoteright$
- **Block:**

  ```math
  \textquoteleft text\textquoteright
  ```

### `\textrangle`

Produces a right angle bracket in text mode (U+232A).

- **Literal:** `\textrangle`
- **Inline:** $\textrangle$
- **Block:**

  ```math
  \textrangle
  ```

### `\textrbrackdbl`

Produces a right double square bracket in text mode (U+27E7).

- **Literal:** `\textrbrackdbl`
- **Inline:** $\textrbrackdbl$
- **Block:**

  ```math
  \textrbrackdbl
  ```

### `\textrecipe`

Produces the recipe/prescription symbol Rx (U+211E).

- **Literal:** `\textrecipe`
- **Inline:** $\textrecipe$
- **Block:**

  ```math
  \textrecipe
  ```

### `\textreferencemark`

Produces the reference mark symbol (U+203B, asterism or reference mark used in East Asian typography).

- **Literal:** `\textreferencemark`
- **Inline:** $\textreferencemark$
- **Block:**

  ```math
  \textreferencemark
  ```

### `\textregistered`

Produces the registered trademark symbol (U+00AE, circled R).

- **Literal:** `\textregistered`
- **Inline:** $\textregistered$
- **Block:**

  ```math
  \textregistered
  ```

### `\textrightarrow`

Produces a rightward arrow in text mode (U+2192).

- **Literal:** `\textrightarrow`
- **Inline:** $\textrightarrow$
- **Block:**

  ```math
  \textrightarrow
  ```

### `\textrquill`

Produces a right quill bracket (U+2046).

- **Literal:** `\textrquill`
- **Inline:** $\textrquill$
- **Block:**

  ```math
  \textrquill
  ```

### `\textsection`

Produces the section sign (U+00A7, S-shaped symbol used for section references).

- **Literal:** `\textsection`
- **Inline:** $\textsection$
- **Block:**

  ```math
  \textsection
  ```

### `\textservicemark`

Produces the service mark symbol (U+2120, SM superscript).

- **Literal:** `\textservicemark`
- **Inline:** $\textservicemark$
- **Block:**

  ```math
  \textservicemark
  ```

### `\textsevenoldstyle`

Produces an old-style (text) figure 7, with descender styling typical of historic typefaces.

- **Literal:** `\textsevenoldstyle`
- **Inline:** $\textsevenoldstyle$
- **Block:**

  ```math
  \textsevenoldstyle
  ```

### `\textsixoldstyle`

Produces an old-style (text) figure 6, with ascender styling typical of historic typefaces.

- **Literal:** `\textsixoldstyle`
- **Inline:** $\textsixoldstyle$
- **Block:**

  ```math
  \textsixoldstyle
  ```

### `\textsterling`

Produces the pound sterling currency symbol (U+00A3).

- **Literal:** `\textsterling`
- **Inline:** $\textsterling$
- **Block:**

  ```math
  \textsterling
  ```

### `\textsurd`

Produces a square root symbol (radical sign, U+221A) in text mode.

- **Literal:** `\textsurd`
- **Inline:** $\textsurd$
- **Block:**

  ```math
  \textsurd
  ```

### `\textthreeoldstyle`

Produces an old-style (text) figure 3, with descender styling typical of historic typefaces.

- **Literal:** `\textthreeoldstyle`
- **Inline:** $\textthreeoldstyle$
- **Block:**

  ```math
  \textthreeoldstyle
  ```

### `\textthreequarters`

Produces the three-quarters fraction symbol (U+00BE).

- **Literal:** `\textthreequarters`
- **Inline:** $\textthreequarters$
- **Block:**

  ```math
  \textthreequarters
  ```

### `\textthreesuperior`

Produces a superscript 3 in text mode (U+00B3, cubed symbol).

- **Literal:** `\textthreesuperior`
- **Inline:** $\textthreesuperior$
- **Block:**

  ```math
  \textthreesuperior
  ```

### `\texttildelow`

Produces a low tilde diacritic modifier (U+02F7).

- **Literal:** `\texttildelow`
- **Inline:** $\texttildelow$
- **Block:**

  ```math
  \texttildelow
  ```

### `\texttimes`

Produces the multiplication sign in text mode (U+00D7).

- **Literal:** `\texttimes`
- **Inline:** $\texttimes$
- **Block:**

  ```math
  \texttimes
  ```

### `\texttrademark`

Produces the trademark symbol (U+2122, TM superscript).

- **Literal:** `\texttrademark`
- **Inline:** $\texttrademark$
- **Block:**

  ```math
  \texttrademark
  ```

### `\texttwooldstyle`

Produces an old-style (text) figure 2, with descender styling typical of historic typefaces.

- **Literal:** `\texttwooldstyle`
- **Inline:** $\texttwooldstyle$
- **Block:**

  ```math
  \texttwooldstyle
  ```

### `\texttwosuperior`

Produces a superscript 2 in text mode (U+00B2, squared symbol).

- **Literal:** `\texttwosuperior`
- **Inline:** $\texttwosuperior$
- **Block:**

  ```math
  \texttwosuperior
  ```

### `\textunderscore`

Produces an underscore character in text mode (U+005F).

- **Literal:** `\textunderscore`
- **Inline:** $\textunderscore$
- **Block:**

  ```math
  \textunderscore
  ```

### `\textuparrow`

Produces an upward arrow in text mode (U+2191).

- **Literal:** `\textuparrow`
- **Inline:** $\textuparrow$
- **Block:**

  ```math
  \textuparrow
  ```

### `\textvisiblespace`

Produces a visible space character (U+2423, open box symbol representing a space).

- **Literal:** `\textvisiblespace`
- **Inline:** $\textvisiblespace$
- **Block:**

  ```math
  \textvisiblespace
  ```

### `\textwon`

Produces the South Korean won currency symbol (U+20A9).

- **Literal:** `\textwon`
- **Inline:** $\textwon$
- **Block:**

  ```math
  \textwon
  ```

### `\textyen`

Produces the Japanese yen (or Chinese yuan) currency symbol (U+00A5).

- **Literal:** `\textyen`
- **Inline:** $\textyen$
- **Block:**

  ```math
  \textyen
  ```

### `\textzerooldstyle`

Produces an old-style (text) figure 0, with styling typical of historic typefaces.

- **Literal:** `\textzerooldstyle`
- **Inline:** $\textzerooldstyle$
- **Block:**

  ```math
  \textzerooldstyle
  ```

## physics

### `(`

Left parenthesis that participates in the physics package automatic closing mechanism. Used as an auto-open delimiter in physics operator expressions.

- **Literal:** `\cos(x)`
- **Inline:** $\cos(x)$
- **Block:**

  ```math
  \cos(x)
  ```

### `)`

Right parenthesis handled by the physics package AutoClose mechanism to close automatically sized delimiters.

- **Literal:** `\cos(x)`
- **Inline:** $\cos(x)$
- **Block:**

  ```math
  \cos(x)
  ```

### `[`

Left square bracket that participates in the physics package automatic closing mechanism for operator expressions.

- **Literal:** `\cos[2](x)`
- **Inline:** $\cos[2](x)$
- **Block:**

  ```math
  \cos[2](x)
  ```

### `\Bqty`

Quantity in curly braces with automatic delimiter sizing. Produces {...} with \left\{\right\}.

- **Literal:** `\Bqty{\frac{x}{y}}`
- **Inline:** $\Bqty{\frac{x}{y}}$
- **Block:**

  ```math
  \Bqty{\frac{x}{y}}
  ```

### `\Im`

Imaginary part operator. Redefined by the physics package to use roman font and automatic bracing.

- **Literal:** `\Im{z}`
- **Inline:** $\Im{z}$
- **Block:**

  ```math
  \Im{z}
  ```

### `\PV`

Typesets the principal value using roman 'P.V.' notation.

- **Literal:** `\PV \int \frac{f(x)}{x} dx`
- **Inline:** $\PV \int \frac{f(x)}{x} dx$
- **Block:**

  ```math
  \PV \int \frac{f(x)}{x} dx
  ```

### `\Pmqty`

Shorthand for a small parenthesized matrix quantity. Equivalent to \mqty*(...) for compact (smallmatrix) output.

- **Literal:** `\Pmqty{a & b \\ c & d}`
- **Inline:** $\Pmqty{a & b \\ c & d}$
- **Block:**

  ```math
  \Pmqty{a & b \\ c & d}
  ```

### `\Pr`

Probability operator with automatic bracing. Redefined by the physics package to support auto-fencing.

- **Literal:** `\Pr(A \cap B)`
- **Inline:** $\Pr(A \cap B)$
- **Block:**

  ```math
  \Pr(A \cap B)
  ```

### `\Probability`

Long-form alias for \Pr. Probability operator with automatic bracing.

- **Literal:** `\Probability(A)`
- **Inline:** $\Probability(A)$
- **Block:**

  ```math
  \Probability(A)
  ```

### `\Re`

Typesets the real part operator. In the physics extension, renders as upright 'Re' with optional automatic parentheses.

- **Literal:** `\Re(z)`
- **Inline:** $\Re(z)$
- **Block:**

  ```math
  \Re(z)
  ```

### `\Res`

Typesets the residue operator 'Res' for complex analysis.

- **Literal:** `\Res[f(z)]`
- **Inline:** $\Res[f(z)]$
- **Block:**

  ```math
  \Res[f(z)]
  ```

### `\Residue`

Typesets the residue operator for complex analysis. Full name alias for \Res.

- **Literal:** `\Residue_{z=z_0} f(z)`
- **Inline:** $\Residue_{z=z_0} f(z)$
- **Block:**

  ```math
  \Residue_{z=z_0} f(z)
  ```

### `\Tr`

Matrix trace operator (capital variant). Typesets 'Tr' as an upright named operator.

- **Literal:** `\Tr(A)`
- **Inline:** $\Tr(A)$
- **Block:**

  ```math
  \Tr(A)
  ```

### `\Trace`

Matrix trace operator (capital variant). Full-name alias for \Tr.

- **Literal:** `\Trace(A)`
- **Inline:** $\Trace(A)$
- **Block:**

  ```math
  \Trace(A)
  ```

### `\abs`

Absolute value with automatic delimiter sizing. Produces |...| with \left|\right| for auto-sizing.

- **Literal:** `\abs{x}`
- **Inline:** $\abs{x}$
- **Block:**

  ```math
  \abs{x}
  ```

### `\absolutevalue`

Absolute value with automatic delimiter sizing. Long-form alias for \abs.

- **Literal:** `\absolutevalue{\frac{x}{y}}`
- **Inline:** $\absolutevalue{\frac{x}{y}}$
- **Block:**

  ```math
  \absolutevalue{\frac{x}{y}}
  ```

### `\acomm`

Anticommutator bracket {A, B} with automatic delimiter sizing.

- **Literal:** `\acomm{A}{B}`
- **Inline:** $\acomm{A}{B}$
- **Block:**

  ```math
  \acomm{A}{B}
  ```

### `\acos`

Inverse cosine (arccos) function with automatic bracing and optional power argument.

- **Literal:** `\acos(x)`
- **Inline:** $\acos(x)$
- **Block:**

  ```math
  \acos(x)
  ```

### `\acosecant`

Inverse cosecant function, long-form verbose alias.

- **Literal:** `\acosecant(x)`
- **Inline:** $\acosecant(x)$
- **Block:**

  ```math
  \acosecant(x)
  ```

### `\acosine`

Inverse cosine function, long-form verbose alias.

- **Literal:** `\acosine(x)`
- **Inline:** $\acosine(x)$
- **Block:**

  ```math
  \acosine(x)
  ```

### `\acot`

Inverse cotangent function with automatic bracing and optional power argument.

- **Literal:** `\acot(x)`
- **Inline:** $\acot(x)$
- **Block:**

  ```math
  \acot(x)
  ```

### `\acotangent`

Inverse cotangent function, long-form verbose alias.

- **Literal:** `\acotangent(x)`
- **Inline:** $\acotangent(x)$
- **Block:**

  ```math
  \acotangent(x)
  ```

### `\acsc`

Inverse cosecant function with automatic bracing and optional power argument.

- **Literal:** `\acsc(x)`
- **Inline:** $\acsc(x)$
- **Block:**

  ```math
  \acsc(x)
  ```

### `\admat`

Anti-diagonal matrix shorthand: fills the anti-diagonal with given values, zeros elsewhere.

- **Literal:** `\mqty(\admat{1,2,3})`
- **Inline:** $\mqty(\admat{1,2,3})$
- **Block:**

  ```math
  \mqty(\admat{1,2,3})
  ```

### `\anticommutator`

Anticommutator bracket {A, B} with automatic delimiter sizing. Long-form alias for \acomm.

- **Literal:** `\anticommutator{A}{B}`
- **Inline:** $\anticommutator{A}{B}$
- **Block:**

  ```math
  \anticommutator{A}{B}
  ```

### `\antidiagonalmatrix`

Anti-diagonal matrix shorthand. Long-form alias for \admat.

- **Literal:** `\mqty(\antidiagonalmatrix{1,2,3})`
- **Inline:** $\mqty(\antidiagonalmatrix{1,2,3})$
- **Block:**

  ```math
  \mqty(\antidiagonalmatrix{1,2,3})
  ```

### `\arccos`

Inverse cosine (arccos) function, redefined by physics to support automatic bracing and optional power argument.

- **Literal:** `\arccos(x)`
- **Inline:** $\arccos(x)$
- **Block:**

  ```math
  \arccos(x)
  ```

### `\arccosecant`

Inverse cosecant function, long-form verbose alias.

- **Literal:** `\arccosecant(x)`
- **Inline:** $\arccosecant(x)$
- **Block:**

  ```math
  \arccosecant(x)
  ```

### `\arccosine`

Inverse cosine function, long-form verbose alias.

- **Literal:** `\arccosine(x)`
- **Inline:** $\arccosine(x)$
- **Block:**

  ```math
  \arccosine(x)
  ```

### `\arccot`

Inverse cotangent function with automatic bracing and optional power argument.

- **Literal:** `\arccot(x)`
- **Inline:** $\arccot(x)$
- **Block:**

  ```math
  \arccot(x)
  ```

### `\arccotangent`

Inverse cotangent function, long-form verbose alias.

- **Literal:** `\arccotangent(x)`
- **Inline:** $\arccotangent(x)$
- **Block:**

  ```math
  \arccotangent(x)
  ```

### `\arccsc`

Inverse cosecant function with automatic bracing and optional power argument.

- **Literal:** `\arccsc(x)`
- **Inline:** $\arccsc(x)$
- **Block:**

  ```math
  \arccsc(x)
  ```

### `\arcsec`

Inverse secant function with automatic bracing and optional power argument.

- **Literal:** `\arcsec(x)`
- **Inline:** $\arcsec(x)$
- **Block:**

  ```math
  \arcsec(x)
  ```

### `\arcsecant`

Inverse secant function, long-form verbose alias.

- **Literal:** `\arcsecant(x)`
- **Inline:** $\arcsecant(x)$
- **Block:**

  ```math
  \arcsecant(x)
  ```

### `\arcsin`

Inverse sine (arcsin) function, redefined by physics to support automatic bracing and optional power argument.

- **Literal:** `\arcsin(x)`
- **Inline:** $\arcsin(x)$
- **Block:**

  ```math
  \arcsin(x)
  ```

### `\arcsine`

Inverse sine function, long-form verbose alias.

- **Literal:** `\arcsine(x)`
- **Inline:** $\arcsine(x)$
- **Block:**

  ```math
  \arcsine(x)
  ```

### `\arctan`

Inverse tangent (arctan) function, redefined by physics to support automatic bracing and optional power argument.

- **Literal:** `\arctan(x)`
- **Inline:** $\arctan(x)$
- **Block:**

  ```math
  \arctan(x)
  ```

### `\arctangent`

Inverse tangent function, long-form verbose alias.

- **Literal:** `\arctangent(x)`
- **Inline:** $\arctangent(x)$
- **Block:**

  ```math
  \arctangent(x)
  ```

### `\asec`

Inverse secant function with automatic bracing and optional power argument. Abbreviated form.

- **Literal:** `\asec(x)`
- **Inline:** $\asec(x)$
- **Block:**

  ```math
  \asec(x)
  ```

### `\asecant`

Inverse secant function, long-form verbose alias.

- **Literal:** `\asecant(x)`
- **Inline:** $\asecant(x)$
- **Block:**

  ```math
  \asecant(x)
  ```

### `\asin`

Inverse sine function with automatic bracing and optional power argument. Abbreviated form.

- **Literal:** `\asin(x)`
- **Inline:** $\asin(x)$
- **Block:**

  ```math
  \asin(x)
  ```

### `\asine`

Inverse sine function, long-form verbose alias.

- **Literal:** `\asine(x)`
- **Inline:** $\asine(x)$
- **Block:**

  ```math
  \asine(x)
  ```

### `\atan`

Inverse tangent function with automatic bracing and optional power argument. Abbreviated form.

- **Literal:** `\atan(x)`
- **Inline:** $\atan(x)$
- **Block:**

  ```math
  \atan(x)
  ```

### `\atangent`

Inverse tangent function, long-form verbose alias.

- **Literal:** `\atangent(x)`
- **Inline:** $\atangent(x)$
- **Block:**

  ```math
  \atangent(x)
  ```

### `\bmqty`

Matrix quantity in square brackets: shorthand for \mqty[...] producing a bracket-delimited matrix.

- **Literal:** `\bmqty{a & b \\ c & d}`
- **Inline:** $\bmqty{a & b \\ c & d}$
- **Block:**

  ```math
  \bmqty{a & b \\ c & d}
  ```

### `\bqty`

Quantity in square brackets with automatic delimiter sizing. Produces [...] with \left[\right].

- **Literal:** `\bqty{\frac{x}{y}}`
- **Inline:** $\bqty{\frac{x}{y}}$
- **Block:**

  ```math
  \bqty{\frac{x}{y}}
  ```

### `\comm`

Commutator bracket [A, B] with automatic delimiter sizing.

- **Literal:** `\comm{A}{B}`
- **Inline:** $\comm{A}{B}$
- **Block:**

  ```math
  \comm{A}{B}
  ```

### `\commutator`

Commutator bracket [A, B] with automatic delimiter sizing. Long-form alias for \comm.

- **Literal:** `\commutator{A}{B}`
- **Inline:** $\commutator{A}{B}$
- **Block:**

  ```math
  \commutator{A}{B}
  ```

### `\cos`

Cosine function, redefined by physics to support automatic bracing and optional power argument.

- **Literal:** `\cos[2](\theta)`
- **Inline:** $\cos[2](\theta)$
- **Block:**

  ```math
  \cos[2](\theta)
  ```

### `\cosecant`

Cosecant function, long-form verbose alias.

- **Literal:** `\cosecant(\theta)`
- **Inline:** $\cosecant(\theta)$
- **Block:**

  ```math
  \cosecant(\theta)
  ```

### `\cosh`

Hyperbolic cosine function, redefined by physics to support automatic bracing and optional power argument.

- **Literal:** `\cosh(x)`
- **Inline:** $\cosh(x)$
- **Block:**

  ```math
  \cosh(x)
  ```

### `\cosine`

Cosine function, long-form verbose alias.

- **Literal:** `\cosine(\theta)`
- **Inline:** $\cosine(\theta)$
- **Block:**

  ```math
  \cosine(\theta)
  ```

### `\cot`

Cotangent function, redefined by physics to support automatic bracing and optional power argument.

- **Literal:** `\cot(x)`
- **Inline:** $\cot(x)$
- **Block:**

  ```math
  \cot(x)
  ```

### `\cotangent`

Cotangent function, long-form verbose alias.

- **Literal:** `\cotangent(x)`
- **Inline:** $\cotangent(x)$
- **Block:**

  ```math
  \cotangent(x)
  ```

### `\coth`

Hyperbolic cotangent function, redefined by physics to support automatic bracing and optional power argument.

- **Literal:** `\coth(x)`
- **Inline:** $\coth(x)$
- **Block:**

  ```math
  \coth(x)
  ```

### `\cp`

Cross product operator symbol. Short alias for \cross.

- **Literal:** `\vb{a} \cp \vb{b}`
- **Inline:** $\vb{a} \cp \vb{b}$
- **Block:**

  ```math
  \vb{a} \cp \vb{b}
  ```

### `\cross`

Cross product operator symbol.

- **Literal:** `\vb{a} \cross \vb{b}`
- **Inline:** $\vb{a} \cross \vb{b}$
- **Block:**

  ```math
  \vb{a} \cross \vb{b}
  ```

### `\crossproduct`

Cross product operator (renders as x with a dot). Alias for \cp and \cross.

- **Literal:** `\vb{a} \crossproduct \vb{b}`
- **Inline:** $\vb{a} \crossproduct \vb{b}$
- **Block:**

  ```math
  \vb{a} \crossproduct \vb{b}
  ```

### `\csc`

Cosecant function with automatic bracing and optional power argument.

- **Literal:** `\csc(\theta)`
- **Inline:** $\csc(\theta)$
- **Block:**

  ```math
  \csc(\theta)
  ```

### `\csch`

Hyperbolic cosecant function with automatic bracing and optional power argument.

- **Literal:** `\csch(x)`
- **Inline:** $\csch(x)$
- **Block:**

  ```math
  \csch(x)
  ```

### `\curl`

Curl differential operator (nabla cross). Accepts an argument to apply the curl to, with automatic bracing.

- **Literal:** `\curl{\vb{F}}`
- **Inline:** $\curl{\vb{F}}$
- **Block:**

  ```math
  \curl{\vb{F}}
  ```

### `\dd`

Differential symbol d in upright (roman) font. Accepts an optional power argument and a required variable argument.

- **Literal:** `\int f(x) \dd{x}`
- **Inline:** $\int f(x) \dd{x}$
- **Block:**

  ```math
  \int f(x) \dd{x}
  ```

### `\derivative`

Ordinary derivative operator. Produces d/dx or df/dx in fraction form.

- **Literal:** `\derivative{f}{x}`
- **Inline:** $\derivative{f}{x}$
- **Block:**

  ```math
  \derivative{f}{x}
  ```

### `\det`

Determinant operator with automatic bracing around its argument.

- **Literal:** `\det(A)`
- **Inline:** $\det(A)$
- **Block:**

  ```math
  \det(A)
  ```

### `\determinant`

Determinant operator with automatic bracing. Long-form alias for \det.

- **Literal:** `\determinant(A)`
- **Inline:** $\determinant(A)$
- **Block:**

  ```math
  \determinant(A)
  ```

### `\diagonalmatrix`

Diagonal matrix elements (for use inside \mqty). Up to eight comma-separated diagonal entries.

- **Literal:** `\mqty[\diagonalmatrix{1,2,3}]`
- **Inline:** $\mqty[\diagonalmatrix{1,2,3}]$
- **Block:**

  ```math
  \mqty[\diagonalmatrix{1,2,3}]
  ```

### `\diffd`

Differential symbol d in upright (roman) font. Synonym for \dd.

- **Literal:** `\int f(x) \diffd{x}`
- **Inline:** $\int f(x) \diffd{x}$
- **Block:**

  ```math
  \int f(x) \diffd{x}
  ```

### `\differential`

Differential symbol d in upright (roman) font. Long-form alias for \dd.

- **Literal:** `\differential{x}`
- **Inline:** $\differential{x}$
- **Block:**

  ```math
  \differential{x}
  ```

### `\div`

Divergence differential operator (nabla dot). Accepts an argument with automatic bracing.

- **Literal:** `\div{\vb{F}}`
- **Inline:** $\div{\vb{F}}$
- **Block:**

  ```math
  \div{\vb{F}}
  ```

### `\divergence`

Divergence differential operator (nabla dot). Long-form alias for \div.

- **Literal:** `\divergence{\vb{F}}`
- **Inline:** $\divergence{\vb{F}}$
- **Block:**

  ```math
  \divergence{\vb{F}}
  ```

### `\divisionsymbol`

Division symbol (obelus, ÷). Renamed from \div by the physics package to free \div for the divergence operator.

- **Literal:** `a \divisionsymbol b`
- **Inline:** $a \divisionsymbol b$
- **Block:**

  ```math
  a \divisionsymbol b
  ```

### `\divsymbol`

Division symbol (obelus, ÷). Short alias for \divisionsymbol.

- **Literal:** `a \divsymbol b`
- **Inline:** $a \divsymbol b$
- **Block:**

  ```math
  a \divsymbol b
  ```

### `\dmat`

Diagonal matrix elements (for use inside \mqty). Short alias for \diagonalmatrix.

- **Literal:** `\mqty[\dmat{1,2,3}]`
- **Inline:** $\mqty[\dmat{1,2,3}]$
- **Block:**

  ```math
  \mqty[\dmat{1,2,3}]
  ```

### `\dotproduct`

Dot product operator. Alias for \vdot.

- **Literal:** `\vb{a} \dotproduct \vb{b}`
- **Inline:** $\vb{a} \dotproduct \vb{b}$
- **Block:**

  ```math
  \vb{a} \dotproduct \vb{b}
  ```

### `\dv`

Ordinary derivative operator. Produces d/dx or df/dx in fraction form.

- **Literal:** `\dv{f}{x}`
- **Inline:** $\dv{f}{x}$
- **Block:**

  ```math
  \dv{f}{x}
  ```

### `\dyad`

Outer product (dyadic product) of two quantum states, written as |a><b|.

- **Literal:** `\dyad{a}{b}`
- **Inline:** $\dyad{a}{b}$
- **Block:**

  ```math
  \dyad{a}{b}
  ```

### `\erf`

Gauss error function with automatic bracing.

- **Literal:** `\erf(x)`
- **Inline:** $\erf(x)$
- **Block:**

  ```math
  \erf(x)
  ```

### `\ev`

Expectation value of an operator, written as <A> or <psi|A|psi>.

- **Literal:** `\ev{A}{\psi}`
- **Inline:** $\ev{A}{\psi}$
- **Block:**

  ```math
  \ev{A}{\psi}
  ```

### `\eval`

Evaluation bar with subscript/superscript limits, written as |_a^b.

- **Literal:** `\eval{f(x)}_0^1`
- **Inline:** $\eval{f(x)}_0^1$
- **Block:**

  ```math
  \eval{f(x)}_0^1
  ```

### `\evaluated`

Evaluation bar with subscript/superscript limits. Long-form alias for \eval.

- **Literal:** `\evaluated{f(x)}_0^1`
- **Inline:** $\evaluated{f(x)}_0^1$
- **Block:**

  ```math
  \evaluated{f(x)}_0^1
  ```

### `\exp`

Exponential function with automatic bracing.

- **Literal:** `\exp(i\theta)`
- **Inline:** $\exp(i\theta)$
- **Block:**

  ```math
  \exp(i\theta)
  ```

### `\expectationvalue`

Expectation value of an operator. Long-form alias for \ev.

- **Literal:** `\expectationvalue{A}{\psi}`
- **Inline:** $\expectationvalue{A}{\psi}$
- **Block:**

  ```math
  \expectationvalue{A}{\psi}
  ```

### `\exponential`

Exponential function operator. Long-form alias for \exp.

- **Literal:** `\exponential(i\pi)`
- **Inline:** $\exponential(i\pi)$
- **Block:**

  ```math
  \exponential(i\pi)
  ```

### `\expval`

Expectation value of an operator. Alias for \ev.

- **Literal:** `\expval{A}{\psi}`
- **Inline:** $\expval{A}{\psi}$
- **Block:**

  ```math
  \expval{A}{\psi}
  ```

### `\fderivative`

Functional derivative operator. Long-form alias for \fdv.

- **Literal:** `\fderivative{F}{g}`
- **Inline:** $\fderivative{F}{g}$
- **Block:**

  ```math
  \fderivative{F}{g}
  ```

### `\fdv`

Functional derivative operator, producing delta F / delta g.

- **Literal:** `\fdv{F}{g}`
- **Inline:** $\fdv{F}{g}$
- **Block:**

  ```math
  \fdv{F}{g}
  ```

### `\flatfrac`

Inline (flat) fraction written as numerator/denominator without vertical stacking.

- **Literal:** `\flatfrac{1}{2}`
- **Inline:** $\flatfrac{1}{2}$
- **Block:**

  ```math
  \flatfrac{1}{2}
  ```

### `\functionalderivative`

Functional derivative operator. Long-form alias for \fdv.

- **Literal:** `\functionalderivative{F}{g}`
- **Inline:** $\functionalderivative{F}{g}$
- **Block:**

  ```math
  \functionalderivative{F}{g}
  ```

### `\grad`

Gradient operator (nabla). Accepts an argument with automatic bracing.

- **Literal:** `\grad{\Psi}`
- **Inline:** $\grad{\Psi}$
- **Block:**

  ```math
  \grad{\Psi}
  ```

### `\gradient`

Gradient operator (nabla). Long-form alias for \grad.

- **Literal:** `\gradient{\Psi}`
- **Inline:** $\gradient{\Psi}$
- **Block:**

  ```math
  \gradient{\Psi}
  ```

### `\gradientnabla`

The nabla symbol used for the gradient operator, with optional arrow decoration.

- **Literal:** `\gradientnabla`
- **Inline:** $\gradientnabla$
- **Block:**

  ```math
  \gradientnabla
  ```

### `\hypcosecant`

Hyperbolic cosecant function. Long-form alias for \csch.

- **Literal:** `\hypcosecant(x)`
- **Inline:** $\hypcosecant(x)$
- **Block:**

  ```math
  \hypcosecant(x)
  ```

### `\hypcosine`

Hyperbolic cosine function. Long-form alias for \cosh.

- **Literal:** `\hypcosine(x)`
- **Inline:** $\hypcosine(x)$
- **Block:**

  ```math
  \hypcosine(x)
  ```

### `\hypcotangent`

Hyperbolic cotangent function. Long-form alias for \coth.

- **Literal:** `\hypcotangent(x)`
- **Inline:** $\hypcotangent(x)$
- **Block:**

  ```math
  \hypcotangent(x)
  ```

### `\hypsecant`

Hyperbolic secant function. Long-form alias for \sech.

- **Literal:** `\hypsecant(x)`
- **Inline:** $\hypsecant(x)$
- **Block:**

  ```math
  \hypsecant(x)
  ```

### `\hypsine`

Hyperbolic sine function. Long-form alias for \sinh.

- **Literal:** `\hypsine(x)`
- **Inline:** $\hypsine(x)$
- **Block:**

  ```math
  \hypsine(x)
  ```

### `\hyptangent`

Hyperbolic tangent function. Long-form alias for \tanh.

- **Literal:** `\hyptangent(x)`
- **Inline:** $\hyptangent(x)$
- **Block:**

  ```math
  \hyptangent(x)
  ```

### `\identitymatrix`

Identity matrix elements for an n-by-n matrix. Long-form alias for \imat.

- **Literal:** `\mqty[\identitymatrix{2}]`
- **Inline:** $\mqty[\identitymatrix{2}]$
- **Block:**

  ```math
  \mqty[\identitymatrix{2}]
  ```

### `\imaginary`

Imaginary part operator. Long-form alias for \Im.

- **Literal:** `\imaginary{z}`
- **Inline:** $\imaginary{z}$
- **Block:**

  ```math
  \imaginary{z}
  ```

### `\imat`

Identity matrix elements for an n-by-n matrix (for use inside \mqty).

- **Literal:** `\mqty[\imat{2}]`
- **Inline:** $\mqty[\imat{2}]$
- **Block:**

  ```math
  \mqty[\imat{2}]
  ```

### `\innerproduct`

Inner product (bra-ket) of two quantum states, written as <a|b>.

- **Literal:** `\innerproduct{\psi}{\phi}`
- **Inline:** $\innerproduct{\psi}{\phi}$
- **Block:**

  ```math
  \innerproduct{\psi}{\phi}
  ```

### `\ip`

Inner product of two quantum states. Short alias for \innerproduct.

- **Literal:** `\ip{\psi}{\phi}`
- **Inline:** $\ip{\psi}{\phi}$
- **Block:**

  ```math
  \ip{\psi}{\phi}
  ```

### `\laplacian`

Laplacian operator (nabla squared). Accepts an argument with automatic bracing.

- **Literal:** `\laplacian{\Psi}`
- **Inline:** $\laplacian{\Psi}$
- **Block:**

  ```math
  \laplacian{\Psi}
  ```

### `\ln`

Natural logarithm with automatic bracing.

- **Literal:** `\ln(x)`
- **Inline:** $\ln(x)$
- **Block:**

  ```math
  \ln(x)
  ```

### `\log`

Logarithm operator with automatic bracing and optional base or power argument. Redefined by the physics package to support automatic fencing.

- **Literal:** `\log(x)`
- **Inline:** $\log(x)$
- **Block:**

  ```math
  \log(x)
  ```

### `\logarithm`

Alias for \log. Logarithm operator with automatic bracing and optional power argument.

- **Literal:** `\logarithm(x)`
- **Inline:** $\logarithm(x)$
- **Block:**

  ```math
  \logarithm(x)
  ```

### `\matrixdeterminant`

Typesets the determinant of a matrix quantity using vertical bar delimiters. Equivalent to \vmqty{...}.

- **Literal:** `\matrixdeterminant{a & b \\ c & d}`
- **Inline:** $\matrixdeterminant{a & b \\ c & d}$
- **Block:**

  ```math
  \matrixdeterminant{a & b \\ c & d}
  ```

### `\matrixel`

Alias for \matrixelement. Typesets a quantum mechanics matrix element in bra-ket notation.

- **Literal:** `\matrixel{\psi}{\hat{H}}{\phi}`
- **Inline:** $\matrixel{\psi}{\hat{H}}{\phi}$
- **Block:**

  ```math
  \matrixel{\psi}{\hat{H}}{\phi}
  ```

### `\matrixelement`

Typesets a quantum mechanics matrix element in bra-ket notation as <bra|operator|ket>.

- **Literal:** `\matrixelement{\psi}{\hat{H}}{\phi}`
- **Inline:** $\matrixelement{\psi}{\hat{H}}{\phi}$
- **Block:**

  ```math
  \matrixelement{\psi}{\hat{H}}{\phi}
  ```

### `\matrixquantity`

Alias for \mqty. Formats a matrix with automatic delimiter based on the following character.

- **Literal:** `\matrixquantity(a & b \\ c & d)`
- **Inline:** $\matrixquantity(a & b \\ c & d)$
- **Block:**

  ```math
  \matrixquantity(a & b \\ c & d)
  ```

### `\mdet`

Alias for \matrixdeterminant. Typesets the determinant of a matrix with vertical bar delimiters.

- **Literal:** `\mdet{a & b \\ c & d}`
- **Inline:** $\mdet{a & b \\ c & d}$
- **Block:**

  ```math
  \mdet{a & b \\ c & d}
  ```

### `\mel`

Short alias for \matrixelement. Typesets a quantum matrix element <bra|operator|ket>.

- **Literal:** `\mel{n}{\hat{H}}{m}`
- **Inline:** $\mel{n}{\hat{H}}{m}$
- **Block:**

  ```math
  \mel{n}{\hat{H}}{m}
  ```

### `\mqty`

Formats matrix contents with automatic delimiter. The delimiter type is determined by the character immediately following the command.

- **Literal:** `\mqty(a & b \\ c & d)`
- **Inline:** $\mqty(a & b \\ c & d)$
- **Block:**

  ```math
  \mqty(a & b \\ c & d)
  ```

### `\naturallogarithm`

Natural logarithm operator with automatic bracing. Alias for \ln with physics-style automatic fencing.

- **Literal:** `\naturallogarithm(x)`
- **Inline:** $\naturallogarithm(x)$
- **Block:**

  ```math
  \naturallogarithm(x)
  ```

### `\norm`

Typesets the norm of a quantity using double vertical bars (||..||) with automatic sizing.

- **Literal:** `\norm{\vb{v}}`
- **Inline:** $\norm{\vb{v}}$
- **Block:**

  ```math
  \norm{\vb{v}}
  ```

### `\op`

Alias for \outerproduct. Typesets an outer product (projector) in Dirac notation as |ket><bra|.

- **Literal:** `\op{\psi}`
- **Inline:** $\op{\psi}$
- **Block:**

  ```math
  \op{\psi}
  ```

### `\order`

Typesets the order-of-magnitude symbol O(...) using calligraphic O with automatic parentheses.

- **Literal:** `\order{x^2}`
- **Inline:** $\order{x^2}$
- **Block:**

  ```math
  \order{x^2}
  ```

### `\outerproduct`

Typesets an outer product (projector) in Dirac notation as |ket><bra|.

- **Literal:** `\outerproduct{\psi}{\phi}`
- **Inline:** $\outerproduct{\psi}{\phi}$
- **Block:**

  ```math
  \outerproduct{\psi}{\phi}
  ```

### `\partialderivative`

Typesets partial derivatives using \partial symbols with automatic fraction layout.

- **Literal:** `\partialderivative{f}{x}`
- **Inline:** $\partialderivative{f}{x}$
- **Block:**

  ```math
  \partialderivative{f}{x}
  ```

### `\paulimatrix`

Typesets one of the Pauli spin matrices. Takes an index 0-3 (or x, y, z) and renders the corresponding 2x2 matrix.

- **Literal:** `\paulimatrix{1}`
- **Inline:** $\paulimatrix{1}$
- **Block:**

  ```math
  \paulimatrix{1}
  ```

### `\pb`

Alias for \poissonbracket. Typesets Poisson brackets {f, g} using curly brace delimiters.

- **Literal:** `\pb{f}{g}`
- **Inline:** $\pb{f}{g}$
- **Block:**

  ```math
  \pb{f}{g}
  ```

### `\pderivative`

Alias for \partialderivative. Typesets partial derivatives using \partial with automatic fraction layout.

- **Literal:** `\pderivative{f}{x}`
- **Inline:** $\pderivative{f}{x}$
- **Block:**

  ```math
  \pderivative{f}{x}
  ```

### `\pdv`

Short alias for \partialderivative. Typesets partial derivatives using \partial notation.

- **Literal:** `\pdv{f}{x}`
- **Inline:** $\pdv{f}{x}$
- **Block:**

  ```math
  \pdv{f}{x}
  ```

### `\pmat`

Short alias for \paulimatrix. Renders one of the Pauli spin matrices by index.

- **Literal:** `\pmat{2}`
- **Inline:** $\pmat{2}$
- **Block:**

  ```math
  \pmat{2}
  ```

### `\pmqty`

Shorthand for a parenthesized matrix quantity. Equivalent to \mqty(...).

- **Literal:** `\pmqty{a & b \\ c & d}`
- **Inline:** $\pmqty{a & b \\ c & d}$
- **Block:**

  ```math
  \pmqty{a & b \\ c & d}
  ```

### `\poissonbracket`

Typesets a Poisson bracket {f, g} using auto-sized curly braces.

- **Literal:** `\poissonbracket{f}{g}`
- **Inline:** $\poissonbracket{f}{g}$
- **Block:**

  ```math
  \poissonbracket{f}{g}
  ```

### `\pqty`

Typesets a quantity in automatic parentheses (...).

- **Literal:** `\pqty{\frac{a}{b}}`
- **Inline:** $\pqty{\frac{a}{b}}$
- **Block:**

  ```math
  \pqty{\frac{a}{b}}
  ```

### `\principalvalue`

Typesets the Cauchy principal value symbol P (calligraphic) applied to an expression.

- **Literal:** `\principalvalue \int \frac{f(x)}{x} dx`
- **Inline:** $\principalvalue \int \frac{f(x)}{x} dx$
- **Block:**

  ```math
  \principalvalue \int \frac{f(x)}{x} dx
  ```

### `\pv`

Short alias for \principalvalue. Typesets the Cauchy principal value using calligraphic P.

- **Literal:** `\pv \int_{-\infty}^{\infty} \frac{f(x)}{x} dx`
- **Inline:** $\pv \int_{-\infty}^{\infty} \frac{f(x)}{x} dx$
- **Block:**

  ```math
  \pv \int_{-\infty}^{\infty} \frac{f(x)}{x} dx
  ```

### `\qall`

Quick-quad text macro that inserts 'all' surrounded by quad spaces.

- **Literal:** `f(x) = 0 \qall x \in \mathbb{R}`
- **Inline:** $f(x) = 0 \qall x \in \mathbb{R}$
- **Block:**

  ```math
  f(x) = 0 \qall x \in \mathbb{R}
  ```

### `\qand`

Quick-quad text macro that inserts 'and' surrounded by quad spaces.

- **Literal:** `a = 1 \qand b = 2`
- **Inline:** $a = 1 \qand b = 2$
- **Block:**

  ```math
  a = 1 \qand b = 2
  ```

### `\qas`

Quick-quad text macro that inserts 'as' surrounded by quad spaces.

- **Literal:** `f(x) \to 0 \qas x \to \infty`
- **Inline:** $f(x) \to 0 \qas x \to \infty$
- **Block:**

  ```math
  f(x) \to 0 \qas x \to \infty
  ```

### `\qassume`

Quick-quad text macro that inserts 'assume' surrounded by quad spaces.

- **Literal:** `\qassume n > 0`
- **Inline:** $\qassume n > 0$
- **Block:**

  ```math
  \qassume n > 0
  ```

### `\qc`

Quick-quad text macro that inserts a comma without surrounding quad spaces (compact form of \qcomma).

- **Literal:** `f(x \qc y)`
- **Inline:** $f(x \qc y)$
- **Block:**

  ```math
  f(x \qc y)
  ```

### `\qcc`

Quick-quad text macro that inserts 'c.c.' (complex conjugate) surrounded by quad spaces.

- **Literal:** `e^{i\theta} + \qcc`
- **Inline:** $e^{i\theta} + \qcc$
- **Block:**

  ```math
  e^{i\theta} + \qcc
  ```

### `\qcomma`

Quick-quad text macro that inserts a comma without surrounding quad spaces.

- **Literal:** `f(a \qcomma b)`
- **Inline:** $f(a \qcomma b)$
- **Block:**

  ```math
  f(a \qcomma b)
  ```

### `\qelse`

Quick-quad text macro that inserts 'else' surrounded by quad spaces.

- **Literal:** `f(x) = x \qif x > 0 \qelse -x`
- **Inline:** $f(x) = x \qif x > 0 \qelse -x$
- **Block:**

  ```math
  f(x) = x \qif x > 0 \qelse -x
  ```

### `\qeven`

Quick-quad text macro that inserts 'even' surrounded by quad spaces.

- **Literal:** `f(x) = 1 \qeven n`
- **Inline:** $f(x) = 1 \qeven n$
- **Block:**

  ```math
  f(x) = 1 \qeven n
  ```

### `\qfor`

Quick-quad text macro that inserts 'for' surrounded by quad spaces.

- **Literal:** `f(x) = x^2 \qfor x > 0`
- **Inline:** $f(x) = x^2 \qfor x > 0$
- **Block:**

  ```math
  f(x) = x^2 \qfor x > 0
  ```

### `\qgiven`

Quick-quad text macro that inserts 'given' surrounded by quad spaces.

- **Literal:** `\Pr(A \qgiven B)`
- **Inline:** $\Pr(A \qgiven B)$
- **Block:**

  ```math
  \Pr(A \qgiven B)
  ```

### `\qif`

Quick-quad text macro that inserts 'if' surrounded by quad spaces.

- **Literal:** `f(x) = 1 \qif x > 0`
- **Inline:** $f(x) = 1 \qif x > 0$
- **Block:**

  ```math
  f(x) = 1 \qif x > 0
  ```

### `\qin`

Quick-quad text macro that inserts 'in' surrounded by quad spaces.

- **Literal:** `x \qin \mathbb{R}`
- **Inline:** $x \qin \mathbb{R}$
- **Block:**

  ```math
  x \qin \mathbb{R}
  ```

### `\qinteger`

Quick-quad text macro that inserts 'integer' surrounded by quad spaces.

- **Literal:** `n \qinteger`
- **Inline:** $n \qinteger$
- **Block:**

  ```math
  n \qinteger
  ```

### `\qlet`

Quick-quad text macro that inserts 'let' surrounded by quad spaces.

- **Literal:** `\qlet x = 1`
- **Inline:** $\qlet x = 1$
- **Block:**

  ```math
  \qlet x = 1
  ```

### `\qodd`

Quick-quad text macro that inserts 'odd' surrounded by quad spaces.

- **Literal:** `f(x) = -1 \qodd n`
- **Inline:** $f(x) = -1 \qodd n$
- **Block:**

  ```math
  f(x) = -1 \qodd n
  ```

### `\qor`

Quick-quad text macro that inserts 'or' surrounded by quad spaces.

- **Literal:** `x = 1 \qor x = -1`
- **Inline:** $x = 1 \qor x = -1$
- **Block:**

  ```math
  x = 1 \qor x = -1
  ```

### `\qotherwise`

Quick-quad text macro that inserts 'otherwise' surrounded by quad spaces.

- **Literal:** `f(x) = 0 \qotherwise`
- **Inline:** $f(x) = 0 \qotherwise$
- **Block:**

  ```math
  f(x) = 0 \qotherwise
  ```

### `\qq`

Quick-quad text macro that inserts arbitrary text surrounded by quad spaces for inline prose in equations.

- **Literal:** `E = mc^2 \qq{where} m \text{ is mass}`
- **Inline:** $E = mc^2 \qq{where} m \text{ is mass}$
- **Block:**

  ```math
  E = mc^2 \qq{where} m \text{ is mass}
  ```

### `\qqtext`

Outputs text surrounded by quad spacing (\quad...\quad). Alias: \qq. Takes an optional star to omit leading quad.

- **Literal:** `\qqtext{where}`
- **Inline:** $\qqtext{where}$
- **Block:**

  ```math
  \qqtext{where}
  ```

### `\qsince`

Outputs the word 'since' surrounded by quad spacing, for use in equation annotations.

- **Literal:** `x = 1 \qsince y = 0`
- **Inline:** $x = 1 \qsince y = 0$
- **Block:**

  ```math
  x = 1 \qsince y = 0
  ```

### `\qthen`

Outputs the word 'then' surrounded by quad spacing, for use in equation annotations.

- **Literal:** `x > 0 \qthen x^2 > 0`
- **Inline:** $x > 0 \qthen x^2 > 0$
- **Block:**

  ```math
  x > 0 \qthen x^2 > 0
  ```

### `\qty`

Automatic-sizing quantity with fences (parentheses by default). Alias for \quantity. Produces auto-sized brackets around the argument.

- **Literal:** `\qty(\frac{a}{b})`
- **Inline:** $\qty(\frac{a}{b})$
- **Block:**

  ```math
  \qty(\frac{a}{b})
  ```

### `\quantity`

Automatic-sizing quantity with fences. Full name alias for \qty.

- **Literal:** `\quantity(\frac{a}{b})`
- **Inline:** $\quantity(\frac{a}{b})$
- **Block:**

  ```math
  \quantity(\frac{a}{b})
  ```

### `\qunless`

Outputs the word 'unless' surrounded by quad spacing, for use in equation annotations.

- **Literal:** `f(x) = 0 \qunless x = 1`
- **Inline:** $f(x) = 0 \qunless x = 1$
- **Block:**

  ```math
  f(x) = 0 \qunless x = 1
  ```

### `\qusing`

Outputs the word 'using' surrounded by quad spacing, for use in equation annotations.

- **Literal:** `x = 1 \qusing \text{substitution}`
- **Inline:** $x = 1 \qusing \text{substitution}$
- **Block:**

  ```math
  x = 1 \qusing \text{substitution}
  ```

### `\rank`

Typesets 'rank' as an upright named operator for the matrix rank function.

- **Literal:** `\rank(A)`
- **Inline:** $\rank(A)$
- **Block:**

  ```math
  \rank(A)
  ```

### `\real`

Alias for \Re in the physics extension. Typesets the real part operator as upright 'Re'.

- **Literal:** `\real(z)`
- **Inline:** $\real(z)$
- **Block:**

  ```math
  \real(z)
  ```

### `\sPmqty`

Small capital plus-minus quantity variant. Typesets a small matrix with an alternate plus-minus pattern.

- **Literal:** `\sPmqty{a & b \\ c & d}`
- **Inline:** $\sPmqty{a & b \\ c & d}$
- **Block:**

  ```math
  \sPmqty{a & b \\ c & d}
  ```

### `\sbmqty`

Square bracket matrix quantity. Typesets a matrix enclosed in square brackets.

- **Literal:** `\sbmqty{a & b \\ c & d}`
- **Inline:** $\sbmqty{a & b \\ c & d}$
- **Block:**

  ```math
  \sbmqty{a & b \\ c & d}
  ```

### `\sec`

Secant function operator. Typesets 'sec' in upright (Roman) text for use as a math operator.

- **Literal:** `\sec x`
- **Inline:** $\sec x$
- **Block:**

  ```math
  \sec x
  ```

### `\secant`

Full-name alias for \sec in the physics extension. Typesets 'sec' as an upright math operator.

- **Literal:** `\secant(\theta)`
- **Inline:** $\secant(\theta)$
- **Block:**

  ```math
  \secant(\theta)
  ```

### `\sech`

Hyperbolic secant function operator. Typesets 'sech' in upright (Roman) text.

- **Literal:** `\sech x`
- **Inline:** $\sech x$
- **Block:**

  ```math
  \sech x
  ```

### `\sin`

Sine function operator. Typesets 'sin' in upright (Roman) text. Does not change size; default limit placement is the same in inline and display modes.

- **Literal:** `\sin x`
- **Inline:** $\sin x$
- **Block:**

  ```math
  \sin x
  ```

### `\sine`

Full-name alias for \sin in the physics extension. Typesets 'sin' as an upright math operator.

- **Literal:** `\sine(x)`
- **Inline:** $\sine(x)$
- **Block:**

  ```math
  \sine(x)
  ```

### `\sinh`

Hyperbolic sine function operator. Typesets 'sinh' in upright (Roman) text. Does not change size; default limit placement is the same in inline and display modes.

- **Literal:** `\sinh x`
- **Inline:** $\sinh x$
- **Block:**

  ```math
  \sinh x
  ```

### `\smallmatrixquantity`

Small matrix quantity. Typesets a matrix in small format enclosed in parentheses. Full name alias for \smqty.

- **Literal:** `\smallmatrixquantity{a & b \\ c & d}`
- **Inline:** $\smallmatrixquantity{a & b \\ c & d}$
- **Block:**

  ```math
  \smallmatrixquantity{a & b \\ c & d}
  ```

### `\smdet`

Small matrix determinant. Typesets a matrix in small format enclosed in vertical bars for a determinant.

- **Literal:** `\smdet{a & b \\ c & d}`
- **Inline:** $\smdet{a & b \\ c & d}$
- **Block:**

  ```math
  \smdet{a & b \\ c & d}
  ```

### `\smqty`

Small matrix quantity. Typesets a matrix in small format enclosed in parentheses.

- **Literal:** `\smqty{a & b \\ c & d}`
- **Inline:** $\smqty{a & b \\ c & d}$
- **Block:**

  ```math
  \smqty{a & b \\ c & d}
  ```

### `\spmqty`

Small plus-minus quantity. Typesets a small matrix with a plus-minus pattern.

- **Literal:** `\spmqty{a & b \\ c & d}`
- **Inline:** $\spmqty{a & b \\ c & d}$
- **Block:**

  ```math
  \spmqty{a & b \\ c & d}
  ```

### `\svmqty`

Single vertical matrix quantity. Typesets a matrix enclosed in single vertical bars.

- **Literal:** `\svmqty{a & b \\ c & d}`
- **Inline:** $\svmqty{a & b \\ c & d}$
- **Block:**

  ```math
  \svmqty{a & b \\ c & d}
  ```

### `\tan`

Tangent function operator. Typesets 'tan' in upright (Roman) text. Does not change size; default limit placement is the same in inline and display modes.

- **Literal:** `\tan(2x-1)`
- **Inline:** $\tan(2x-1)$
- **Block:**

  ```math
  \tan(2x-1)
  ```

### `\tangent`

Full-name alias for \tan in the physics extension. Typesets 'tan' as an upright math operator.

- **Literal:** `\tangent(x)`
- **Inline:** $\tangent(x)$
- **Block:**

  ```math
  \tangent(x)
  ```

### `\tanh`

Hyperbolic tangent function operator. Typesets 'tanh' in upright (Roman) text. Does not change size; default limit placement is the same in inline and display modes.

- **Literal:** `\tanh(2x-1)`
- **Inline:** $\tanh(2x-1)$
- **Block:**

  ```math
  \tanh(2x-1)
  ```

### `\tr`

Matrix trace operator. Typesets 'tr' as an upright named operator.

- **Literal:** `\tr(A)`
- **Inline:** $\tr(A)$
- **Block:**

  ```math
  \tr(A)
  ```

### `\trace`

Matrix trace operator. Full-name alias for \tr.

- **Literal:** `\trace(A)`
- **Inline:** $\trace(A)$
- **Block:**

  ```math
  \trace(A)
  ```

### `\va`

Vector arrow accent. Places an arrow accent over the argument to denote a vector. Short alias for \vectorarrow.

- **Literal:** `\va{r}`
- **Inline:** $\va{r}$
- **Block:**

  ```math
  \va{r}
  ```

### `\var`

Variation (functional derivative differential). Typesets a variation operator, similar to \delta but for functional calculus. Short alias for \variation.

- **Literal:** `\var{F}`
- **Inline:** $\var{F}$
- **Block:**

  ```math
  \var{F}
  ```

### `\variation`

Variation (functional derivative differential). Full-name alias for \var.

- **Literal:** `\variation{F}`
- **Inline:** $\variation{F}$
- **Block:**

  ```math
  \variation{F}
  ```

### `\vb`

Vector bold. Renders the argument in bold (or bold-italic for Latin and Greek letters) to denote a vector. Short alias for \vectorbold.

- **Literal:** `\vb{r}`
- **Inline:** $\vb{r}$
- **Block:**

  ```math
  \vb{r}
  ```

### `\vdot`

Velocity dot (time derivative dot). Places a dot accent above the argument, or used as a vector dot product operator.

- **Literal:** `\va{A} \vdot \va{B}`
- **Inline:** $\va{A} \vdot \va{B}$
- **Block:**

  ```math
  \va{A} \vdot \va{B}
  ```

### `\vectorarrow`

Vector arrow accent. Full-name alias for \va. Places an arrow over the argument to denote a vector.

- **Literal:** `\vectorarrow{r}`
- **Inline:** $\vectorarrow{r}$
- **Block:**

  ```math
  \vectorarrow{r}
  ```

### `\vectorbold`

Vector bold. Full-name alias for \vb. Renders the argument in bold to denote a vector.

- **Literal:** `\vectorbold{r}`
- **Inline:** $\vectorbold{r}$
- **Block:**

  ```math
  \vectorbold{r}
  ```

### `\vectorunit`

Unit vector. Full-name alias for \vu. Places a hat accent over the argument to denote a unit vector.

- **Literal:** `\vectorunit{e}`
- **Inline:** $\vectorunit{e}$
- **Block:**

  ```math
  \vectorunit{e}
  ```

### `\vmqty`

Vertical matrix quantity. Typesets a matrix enclosed in vertical bars (determinant-style).

- **Literal:** `\vmqty{a & b \\ c & d}`
- **Inline:** $\vmqty{a & b \\ c & d}$
- **Block:**

  ```math
  \vmqty{a & b \\ c & d}
  ```

### `\vnabla`

Vector nabla (del) operator. Renders the nabla symbol as a vector operator (with arrow or bold depending on configuration).

- **Literal:** `\vnabla \cdot \va{E}`
- **Inline:** $\vnabla \cdot \va{E}$
- **Block:**

  ```math
  \vnabla \cdot \va{E}
  ```

### `\vqty`

Vertical quantity. Typesets the argument enclosed in vertical bars (absolute value style).

- **Literal:** `\vqty{\frac{a}{b}}`
- **Inline:** $\vqty{\frac{a}{b}}$
- **Block:**

  ```math
  \vqty{\frac{a}{b}}
  ```

### `\vu`

Unit vector. Places a hat accent over the argument to denote a unit vector. Short alias for \vectorunit.

- **Literal:** `\vu{e}`
- **Inline:** $\vu{e}$
- **Block:**

  ```math
  \vu{e}
  ```

### `\xmat`

X matrix. Fills a matrix of given dimensions with a repeated element or indexed elements. Short alias for \xmatrix.

- **Literal:** `\xmat{a}{2}{3}`
- **Inline:** $\xmat{a}{2}{3}$
- **Block:**

  ```math
  \xmat{a}{2}{3}
  ```

### `\xmatrix`

X matrix. Full-name alias for \xmat. Fills a matrix of given dimensions with a repeated element.

- **Literal:** `\xmatrix{a}{2}{3}`
- **Inline:** $\xmatrix{a}{2}{3}$
- **Block:**

  ```math
  \xmatrix{a}{2}{3}
  ```

### `\zeromatrix`

Zero matrix. Typesets a matrix filled with zeros. Full-name alias for \zmat.

- **Literal:** `\zeromatrix{2}{3}`
- **Inline:** $\zeromatrix{2}{3}$
- **Block:**

  ```math
  \zeromatrix{2}{3}
  ```

### `\zmat`

Zero matrix. Typesets a matrix filled with zeros.

- **Literal:** `\zmat{2}{3}`
- **Inline:** $\zmat{2}{3}$
- **Block:**

  ```math
  \zmat{2}{3}
  ```

### `]`

Right square bracket handled by the physics package AutoClose mechanism.

- **Literal:** `\cos[2](x)`
- **Inline:** $\cos[2](x)$
- **Block:**

  ```math
  \cos[2](x)
  ```

## ams

### `Bmatrix`

Matrix environment with curly brace delimiters { }.

- **Literal:** `\begin{Bmatrix} a & b \\ c & d \end{Bmatrix}`
- **Inline:** $\begin{Bmatrix} a & b \\ c & d \end{Bmatrix}$
- **Block:**

  ```math
  \begin{Bmatrix} a & b \\ c & d \end{Bmatrix}
  ```

### `Vmatrix`

Matrix environment with double vertical bar delimiters || ||.

- **Literal:** `\begin{Vmatrix} a & b \\ c & d \end{Vmatrix}`
- **Inline:** $\begin{Vmatrix} a & b \\ c & d \end{Vmatrix}$
- **Block:**

  ```math
  \begin{Vmatrix} a & b \\ c & d \end{Vmatrix}
  ```

### `\Bbbk`

Blackboard bold lowercase letter k.

- **Literal:** `\Bbbk`
- **Inline:** $\Bbbk$
- **Block:**

  ```math
  \Bbbk
  ```

### `\Box`

Open (unfilled) square symbol, used in modal logic for the necessity operator.

- **Literal:** `\Box P`
- **Inline:** $\Box P$
- **Block:**

  ```math
  \Box P
  ```

### `\Bumpeq`

Capital bumped equal relation: equals sign with a larger bump (double arc) on top.

- **Literal:** `a \Bumpeq b`
- **Inline:** $a \Bumpeq b$
- **Block:**

  ```math
  a \Bumpeq b
  ```

### `\Cap`

Double intersection binary operator (double cap).

- **Literal:** `A \Cap B`
- **Inline:** $A \Cap B$
- **Block:**

  ```math
  A \Cap B
  ```

### `\Cup`

Double union binary operator (double cup).

- **Literal:** `A \Cup B`
- **Inline:** $A \Cup B$
- **Block:**

  ```math
  A \Cup B
  ```

### `\DeclareMathOperator`

Defines a new named math operator that is typeset in Roman font with proper spacing. Use the starred form \DeclareMathOperator* for operators that support limits (subscripts below).

- **Literal:** `\DeclareMathOperator{\argmax}{arg\,max}`
- **Inline:** $\DeclareMathOperator{\argmax}{arg\,max}$
- **Block:**

  ```math
  \DeclareMathOperator{\argmax}{arg\,max}
  ```

### `\Diamond`

Large open diamond symbol.

- **Literal:** `\Diamond`
- **Inline:** $\Diamond$
- **Block:**

  ```math
  \Diamond
  ```

### `\Doteq`

Equals sign with a dot above it (a larger or alternate dotted equality relation).

- **Literal:** `a \Doteq b`
- **Inline:** $a \Doteq b$
- **Block:**

  ```math
  a \Doteq b
  ```

### `\Finv`

Turned capital F symbol (resembles an upside-down capital F).

- **Literal:** `\Finv`
- **Inline:** $\Finv$
- **Block:**

  ```math
  \Finv
  ```

### `\Game`

Rotated capital G symbol (used in game theory and related fields).

- **Literal:** `\Game`
- **Inline:** $\Game$
- **Block:**

  ```math
  \Game
  ```

### `\Join`

Produces the bowtie (join) relation symbol, used in relational algebra to denote natural join of relations.

- **Literal:** `R \Join S`
- **Inline:** $R \Join S$
- **Block:**

  ```math
  R \Join S
  ```

### `\Lleftarrow`

Produces a triple leftward arrow (three-line left arrow), a heavy left arrow with double shaft.

- **Literal:** `A \Lleftarrow B`
- **Inline:** $A \Lleftarrow B$
- **Block:**

  ```math
  A \Lleftarrow B
  ```

### `\Lsh`

Produces an upward-then-right arrow (left-shift arrow), resembling a return or shift symbol pointing left-upward.

- **Literal:** `A \Lsh B`
- **Inline:** $A \Lsh B$
- **Block:**

  ```math
  A \Lsh B
  ```

### `\Rrightarrow`

Triple right arrow (double-stroke right arrow), used in logic and category theory.

- **Literal:** `A \Rrightarrow B`
- **Inline:** $A \Rrightarrow B$
- **Block:**

  ```math
  A \Rrightarrow B
  ```

### `\Rsh`

Right-shift arrow (an arrow curving up then right), used to represent a right-shift or raise operation.

- **Literal:** `\Rsh`
- **Inline:** $\Rsh$
- **Block:**

  ```math
  \Rsh
  ```

### `\Subset`

Double subset relation symbol (compact inclusion), used in topology for relatively compact subsets.

- **Literal:** `A \Subset B`
- **Inline:** $A \Subset B$
- **Block:**

  ```math
  A \Subset B
  ```

### `\Supset`

Double superset relation symbol (strict superset of superset).

- **Literal:** `A \Supset B`
- **Inline:** $A \Supset B$
- **Block:**

  ```math
  A \Supset B
  ```

### `\Vdash`

Double-struck vertical bar followed by dash, used in logic for forcing or strong entailment.

- **Literal:** `p \Vdash q`
- **Inline:** $p \Vdash q$
- **Block:**

  ```math
  p \Vdash q
  ```

### `\Vvdash`

Triple vertical bars followed by a dash, used in modal and forcing logics.

- **Literal:** `p \Vvdash q`
- **Inline:** $p \Vvdash q$
- **Block:**

  ```math
  p \Vvdash q
  ```

### `\approxeq`

Approximately equal to relation symbol.

- **Literal:** `a \approxeq b`
- **Inline:** $a \approxeq b$
- **Block:**

  ```math
  a \approxeq b
  ```

### `\backepsilon`

Reversed epsilon symbol, used as a 'such that' relation in set notation.

- **Literal:** `x \backepsilon S`
- **Inline:** $x \backepsilon S$
- **Block:**

  ```math
  x \backepsilon S
  ```

### `\backprime`

Reversed prime symbol.

- **Literal:** `f\backprime`
- **Inline:** $f\backprime$
- **Block:**

  ```math
  f\backprime
  ```

### `\backsim`

Reversed tilde (similar to) relation symbol.

- **Literal:** `a \backsim b`
- **Inline:** $a \backsim b$
- **Block:**

  ```math
  a \backsim b
  ```

### `\backsimeq`

Reversed tilde-equal (similar or equal to) relation symbol.

- **Literal:** `a \backsimeq b`
- **Inline:** $a \backsimeq b$
- **Block:**

  ```math
  a \backsimeq b
  ```

### `\barwedge`

Binary operator representing the Sheffer stroke (NAND), depicted as a wedge with a bar.

- **Literal:** `a \barwedge b`
- **Inline:** $a \barwedge b$
- **Block:**

  ```math
  a \barwedge b
  ```

### `\because`

Because symbol (three dots in a downward triangle), used in logical reasoning.

- **Literal:** `P \because Q`
- **Inline:** $P \because Q$
- **Block:**

  ```math
  P \because Q
  ```

### `\beth`

Hebrew letter beth, used in set theory for beth numbers (cardinalities).

- **Literal:** `\beth_1`
- **Inline:** $\beth_1$
- **Block:**

  ```math
  \beth_1
  ```

### `\between`

Between relation symbol.

- **Literal:** `a \between b`
- **Inline:** $a \between b$
- **Block:**

  ```math
  a \between b
  ```

### `\bigstar`

Large filled star symbol.

- **Literal:** `\bigstar`
- **Inline:** $\bigstar$
- **Block:**

  ```math
  \bigstar
  ```

### `\binom`

Produces a binomial coefficient (n choose k) with the two arguments stacked vertically inside parentheses.

- **Literal:** `\binom{n}{k}`
- **Inline:** $\binom{n}{k}$
- **Block:**

  ```math
  \binom{n}{k}
  ```

### `\blacklozenge`

Solid (filled) lozenge (diamond) symbol.

- **Literal:** `\blacklozenge`
- **Inline:** $\blacklozenge$
- **Block:**

  ```math
  \blacklozenge
  ```

### `\blacksquare`

Solid (filled) square symbol, commonly used as a QED marker at the end of proofs.

- **Literal:** `\blacksquare`
- **Inline:** $\blacksquare$
- **Block:**

  ```math
  \blacksquare
  ```

### `\blacktriangle`

Solid (filled) upward-pointing triangle symbol.

- **Literal:** `\blacktriangle`
- **Inline:** $\blacktriangle$
- **Block:**

  ```math
  \blacktriangle
  ```

### `\blacktriangledown`

Solid (filled) downward-pointing triangle symbol.

- **Literal:** `\blacktriangledown`
- **Inline:** $\blacktriangledown$
- **Block:**

  ```math
  \blacktriangledown
  ```

### `\blacktriangleleft`

Solid (filled) leftward-pointing triangle symbol.

- **Literal:** `\blacktriangleleft`
- **Inline:** $\blacktriangleleft$
- **Block:**

  ```math
  \blacktriangleleft
  ```

### `\blacktriangleright`

Solid (filled) rightward-pointing triangle symbol.

- **Literal:** `\blacktriangleright`
- **Inline:** $\blacktriangleright$
- **Block:**

  ```math
  \blacktriangleright
  ```

### `\boxdot`

Binary operator: a square with a dot inside.

- **Literal:** `a \boxdot b`
- **Inline:** $a \boxdot b$
- **Block:**

  ```math
  a \boxdot b
  ```

### `\boxed`

Draws a box around its argument in math mode, often used to highlight a key result.

- **Literal:** `\boxed{E = mc^2}`
- **Inline:** $\boxed{E = mc^2}$
- **Block:**

  ```math
  \boxed{E = mc^2}
  ```

### `\boxminus`

Binary operator: a square with a minus sign inside.

- **Literal:** `a \boxminus b`
- **Inline:** $a \boxminus b$
- **Block:**

  ```math
  a \boxminus b
  ```

### `\boxplus`

Binary operator: a square with a plus sign inside.

- **Literal:** `a \boxplus b`
- **Inline:** $a \boxplus b$
- **Block:**

  ```math
  a \boxplus b
  ```

### `\boxtimes`

Binary operator: a square with a times (cross) sign inside.

- **Literal:** `a \boxtimes b`
- **Inline:** $a \boxtimes b$
- **Block:**

  ```math
  a \boxtimes b
  ```

### `\bumpeq`

Bumped equal relation: equals sign with a bump (arc) on top.

- **Literal:** `a \bumpeq b`
- **Inline:** $a \bumpeq b$
- **Block:**

  ```math
  a \bumpeq b
  ```

### `\centerdot`

Centered dot binary operator.

- **Literal:** `a \centerdot b`
- **Inline:** $a \centerdot b$
- **Block:**

  ```math
  a \centerdot b
  ```

### `\cfrac`

Continued fraction command: like \frac but always renders in display style, suitable for nested continued fractions.

- **Literal:** `\cfrac{1}{1+\cfrac{1}{2}}`
- **Inline:** $\cfrac{1}{1+\cfrac{1}{2}}$
- **Block:**

  ```math
  \cfrac{1}{1+\cfrac{1}{2}}
  ```

### `\checkmark`

Check mark (tick) symbol.

- **Literal:** `\checkmark`
- **Inline:** $\checkmark$
- **Block:**

  ```math
  \checkmark
  ```

### `\circeq`

Circle-equals relation: equals sign with a circle on top.

- **Literal:** `a \circeq b`
- **Inline:** $a \circeq b$
- **Block:**

  ```math
  a \circeq b
  ```

### `\circlearrowleft`

Counterclockwise circular arrow.

- **Literal:** `\circlearrowleft`
- **Inline:** $\circlearrowleft$
- **Block:**

  ```math
  \circlearrowleft
  ```

### `\circlearrowright`

Clockwise circular arrow.

- **Literal:** `\circlearrowright`
- **Inline:** $\circlearrowright$
- **Block:**

  ```math
  \circlearrowright
  ```

### `\circledR`

Registered trademark symbol (circled R).

- **Literal:** `\circledR`
- **Inline:** $\circledR$
- **Block:**

  ```math
  \circledR
  ```

### `\circledS`

Circled S symbol.

- **Literal:** `\circledS`
- **Inline:** $\circledS$
- **Block:**

  ```math
  \circledS
  ```

### `\circledast`

Binary operator: an asterisk enclosed in a circle.

- **Literal:** `a \circledast b`
- **Inline:** $a \circledast b$
- **Block:**

  ```math
  a \circledast b
  ```

### `\circledcirc`

Binary operator: a small circle enclosed in a larger circle.

- **Literal:** `a \circledcirc b`
- **Inline:** $a \circledcirc b$
- **Block:**

  ```math
  a \circledcirc b
  ```

### `\circleddash`

Binary operator: a dash (minus) enclosed in a circle.

- **Literal:** `a \circleddash b`
- **Inline:** $a \circleddash b$
- **Block:**

  ```math
  a \circleddash b
  ```

### `\complement`

Set complement symbol.

- **Literal:** `A^\complement`
- **Inline:** $A^\complement$
- **Block:**

  ```math
  A^\complement
  ```

### `\curlyeqprec`

Curly-equal-precedes relation: curly less-than-or-equal ordering relation.

- **Literal:** `a \curlyeqprec b`
- **Inline:** $a \curlyeqprec b$
- **Block:**

  ```math
  a \curlyeqprec b
  ```

### `\curlyeqsucc`

Curly-equal-succeeds relation: curly greater-than-or-equal ordering relation.

- **Literal:** `a \curlyeqsucc b`
- **Inline:** $a \curlyeqsucc b$
- **Block:**

  ```math
  a \curlyeqsucc b
  ```

### `\curlyvee`

Curly logical OR binary operator.

- **Literal:** `a \curlyvee b`
- **Inline:** $a \curlyvee b$
- **Block:**

  ```math
  a \curlyvee b
  ```

### `\curlywedge`

Curly logical AND binary operator.

- **Literal:** `a \curlywedge b`
- **Inline:** $a \curlywedge b$
- **Block:**

  ```math
  a \curlywedge b
  ```

### `\curvearrowleft`

Counterclockwise curved arrow.

- **Literal:** `\curvearrowleft`
- **Inline:** $\curvearrowleft$
- **Block:**

  ```math
  \curvearrowleft
  ```

### `\curvearrowright`

Curved arrow pointing to the right (clockwise curved arrow).

- **Literal:** `\curvearrowright`
- **Inline:** $\curvearrowright$
- **Block:**

  ```math
  \curvearrowright
  ```

### `\daleth`

Hebrew letter daleth (ד). Used in set theory for certain infinite cardinalities.

- **Literal:** `\daleth`
- **Inline:** $\daleth$
- **Block:**

  ```math
  \daleth
  ```

### `\dashleftarrow`

Dashed left-pointing arrow.

- **Literal:** `\dashleftarrow`
- **Inline:** $\dashleftarrow$
- **Block:**

  ```math
  \dashleftarrow
  ```

### `\dashrightarrow`

Dashed right-pointing arrow.

- **Literal:** `\dashrightarrow`
- **Inline:** $\dashrightarrow$
- **Block:**

  ```math
  \dashrightarrow
  ```

### `\dbinom`

Binomial coefficient displayed in display style (larger form) even in inline math mode.

- **Literal:** `\dbinom{n-1}{k-1}`
- **Inline:** $\dbinom{n-1}{k-1}$
- **Block:**

  ```math
  \dbinom{n-1}{k-1}
  ```

### `\ddddot`

Fourth derivative accent: places four dots above the argument.

- **Literal:** `\ddddot{x}`
- **Inline:** $\ddddot{x}$
- **Block:**

  ```math
  \ddddot{x}
  ```

### `\dddot`

Third derivative accent: places three dots above the argument.

- **Literal:** `\dddot{x}`
- **Inline:** $\dddot{x}$
- **Block:**

  ```math
  \dddot{x}
  ```

### `\dfrac`

Fraction displayed in display style (larger form) even in inline math mode.

- **Literal:** `\dfrac{a-1}{b-1}`
- **Inline:** $\dfrac{a-1}{b-1}$
- **Block:**

  ```math
  \dfrac{a-1}{b-1}
  ```

### `\diagdown`

Diagonal line going down-right.

- **Literal:** `\diagdown`
- **Inline:** $\diagdown$
- **Block:**

  ```math
  \diagdown
  ```

### `\diagup`

Diagonal line going up-right.

- **Literal:** `\diagup`
- **Inline:** $\diagup$
- **Block:**

  ```math
  \diagup
  ```

### `\digamma`

Greek letter digamma (an archaic letter used in some mathematical contexts).

- **Literal:** `\digamma`
- **Inline:** $\digamma$
- **Block:**

  ```math
  \digamma
  ```

### `\divideontimes`

Division-times binary operator: a times symbol with a division line through it.

- **Literal:** `a \divideontimes b`
- **Inline:** $a \divideontimes b$
- **Block:**

  ```math
  a \divideontimes b
  ```

### `\doteqdot`

Equals sign with dots above and below (equivalent to \Doteq in most implementations).

- **Literal:** `a \doteqdot b`
- **Inline:** $a \doteqdot b$
- **Block:**

  ```math
  a \doteqdot b
  ```

### `\dotplus`

Plus sign with a dot above it, used as a binary operator.

- **Literal:** `a \dotplus b`
- **Inline:** $a \dotplus b$
- **Block:**

  ```math
  a \dotplus b
  ```

### `\doublebarwedge`

Double-bar wedge binary operator.

- **Literal:** `a \doublebarwedge b`
- **Inline:** $a \doublebarwedge b$
- **Block:**

  ```math
  a \doublebarwedge b
  ```

### `\doublecap`

Double intersection operator (two stacked cap/intersection symbols).

- **Literal:** `A \doublecap B`
- **Inline:** $A \doublecap B$
- **Block:**

  ```math
  A \doublecap B
  ```

### `\doublecup`

Double union operator (two stacked cup/union symbols).

- **Literal:** `A \doublecup B`
- **Inline:** $A \doublecup B$
- **Block:**

  ```math
  A \doublecup B
  ```

### `\downdownarrows`

Two parallel downward-pointing arrows.

- **Literal:** `\downdownarrows`
- **Inline:** $\downdownarrows$
- **Block:**

  ```math
  \downdownarrows
  ```

### `\downharpoonleft`

Downward harpoon with barb on the left side.

- **Literal:** `\downharpoonleft`
- **Inline:** $\downharpoonleft$
- **Block:**

  ```math
  \downharpoonleft
  ```

### `\downharpoonright`

Downward harpoon with barb on the right side.

- **Literal:** `\downharpoonright`
- **Inline:** $\downharpoonright$
- **Block:**

  ```math
  \downharpoonright
  ```

### `\eqcirc`

Equals sign with a circle around it (equality in a circle relation).

- **Literal:** `a \eqcirc b`
- **Inline:** $a \eqcirc b$
- **Block:**

  ```math
  a \eqcirc b
  ```

### `\eqref`

Produces a reference to a numbered equation, formatting the number in parentheses. Unlike \ref, \eqref automatically adds parentheses.

- **Literal:** `\eqref{eq:1}`
- **Inline:** $\eqref{eq:1}$
- **Block:**

  ```math
  \eqref{eq:1}
  ```

### `\eqsim`

Equals sign with a tilde below (equals-similar relation).

- **Literal:** `a \eqsim b`
- **Inline:** $a \eqsim b$
- **Block:**

  ```math
  a \eqsim b
  ```

### `\eqslantgtr`

Slanted greater-than-or-equal relation symbol.

- **Literal:** `a \eqslantgtr b`
- **Inline:** $a \eqslantgtr b$
- **Block:**

  ```math
  a \eqslantgtr b
  ```

### `\eqslantless`

Slanted less-than-or-equal relation symbol.

- **Literal:** `a \eqslantless b`
- **Inline:** $a \eqslantless b$
- **Block:**

  ```math
  a \eqslantless b
  ```

### `\eth`

Eth: the Old English/Icelandic letter eth, used in mathematics (e.g. in partial derivative notation in some contexts).

- **Literal:** `\eth`
- **Inline:** $\eth$
- **Block:**

  ```math
  \eth
  ```

### `\fallingdotseq`

Approximately equal relation with a falling arrangement of dots (dots descend left to right above the equals sign).

- **Literal:** `a \fallingdotseq b`
- **Inline:** $a \fallingdotseq b$
- **Block:**

  ```math
  a \fallingdotseq b
  ```

### `\genfrac`

Generalized fraction command allowing full control over delimiters, line thickness, and math style.

- **Literal:** `\genfrac{(}{]}{2pt}{0}{a}{a+1}`
- **Inline:** $\genfrac{(}{]}{2pt}{0}{a}{a+1}$
- **Block:**

  ```math
  \genfrac{(}{]}{2pt}{0}{a}{a+1}
  ```

### `\geqq`

Greater-than-or-equal relation with double horizontal bar (strict greater-than-or-equal).

- **Literal:** `a \geqq b`
- **Inline:** $a \geqq b$
- **Block:**

  ```math
  a \geqq b
  ```

### `\geqslant`

Greater-than-or-equal relation with a slanted horizontal bar.

- **Literal:** `a \geqslant b`
- **Inline:** $a \geqslant b$
- **Block:**

  ```math
  a \geqslant b
  ```

### `\ggg`

Triple greater-than symbol (much much greater than).

- **Literal:** `a \ggg b`
- **Inline:** $a \ggg b$
- **Block:**

  ```math
  a \ggg b
  ```

### `\gggtr`

Triple greater-than symbol (much much greater than). Synonym for \ggg.

- **Literal:** `a \gggtr b`
- **Inline:** $a \gggtr b$
- **Block:**

  ```math
  a \gggtr b
  ```

### `\gimel`

Hebrew letter gimel, used in set theory for certain infinite cardinalities.

- **Literal:** `\gimel`
- **Inline:** $\gimel$
- **Block:**

  ```math
  \gimel
  ```

### `\gnapprox`

Greater-than but not approximately equal to relation.

- **Literal:** `a \gnapprox b`
- **Inline:** $a \gnapprox b$
- **Block:**

  ```math
  a \gnapprox b
  ```

### `\gneq`

Greater-than but not equal relation.

- **Literal:** `a \gneq b`
- **Inline:** $a \gneq b$
- **Block:**

  ```math
  a \gneq b
  ```

### `\gneqq`

Greater-than but not double-equal (not greater-than-or-equal with double bar) relation.

- **Literal:** `a \gneqq b`
- **Inline:** $a \gneqq b$
- **Block:**

  ```math
  a \gneqq b
  ```

### `\gnsim`

Greater-than but not similar to relation.

- **Literal:** `a \gnsim b`
- **Inline:** $a \gnsim b$
- **Block:**

  ```math
  a \gnsim b
  ```

### `\gtrapprox`

Greater-than or approximately equal to relation.

- **Literal:** `a \gtrapprox b`
- **Inline:** $a \gtrapprox b$
- **Block:**

  ```math
  a \gtrapprox b
  ```

### `\gtrdot`

Greater-than sign with a dot (used as a binary relation in some mathematical contexts).

- **Literal:** `a \gtrdot b`
- **Inline:** $a \gtrdot b$
- **Block:**

  ```math
  a \gtrdot b
  ```

### `\gtreqless`

Produces a relation symbol combining greater-than, equal-to, and less-than (the symbol looks like > with = and < stacked).

- **Literal:** `a \gtreqless b`
- **Inline:** $a \gtreqless b$
- **Block:**

  ```math
  a \gtreqless b
  ```

### `\gtreqqless`

Produces a relation symbol combining greater-than, double-equal-to, and less-than (variant of \gtreqless with doubled equal sign).

- **Literal:** `a \gtreqqless b`
- **Inline:** $a \gtreqqless b$
- **Block:**

  ```math
  a \gtreqqless b
  ```

### `\gtrless`

Produces the greater-than-or-less-than relation symbol.

- **Literal:** `a \gtrless b`
- **Inline:** $a \gtrless b$
- **Block:**

  ```math
  a \gtrless b
  ```

### `\gtrsim`

Produces the greater-than-or-similar-to relation symbol (greater-than with tilde).

- **Literal:** `a \gtrsim b`
- **Inline:** $a \gtrsim b$
- **Block:**

  ```math
  a \gtrsim b
  ```

### `\gvertneqq`

Produces the greater-than-and-not-double-equal relation symbol, a variant of \gneqq using a vertical stroke.

- **Literal:** `a \gvertneqq b`
- **Inline:** $a \gvertneqq b$
- **Block:**

  ```math
  a \gvertneqq b
  ```

### `\hslash`

Produces the reduced Planck constant (h-bar), the symbol h with a horizontal stroke, used in quantum mechanics.

- **Literal:** `E = \hslash \omega`
- **Inline:** $E = \hslash \omega$
- **Block:**

  ```math
  E = \hslash \omega
  ```

### `\idotsint`

Produces a multiple integral sign with dots between the integral signs, used when the number of integrals is variable or unspecified.

- **Literal:** `\idotsint_V f(u_1, \dots, u_k) \, du_1 \cdots du_k`
- **Inline:** $\idotsint_V f(u_1, \dots, u_k) \, du_1 \cdots du_k$
- **Block:**

  ```math
  \idotsint_V f(u_1, \dots, u_k) \, du_1 \cdots du_k
  ```

### `\iiiint`

Produces a quadruple integral sign (four integral symbols) with properly adjusted spacing between them.

- **Literal:** `\iiiint_V f(x,y,z,w) \, dx \, dy \, dz \, dw`
- **Inline:** $\iiiint_V f(x,y,z,w) \, dx \, dy \, dz \, dw$
- **Block:**

  ```math
  \iiiint_V f(x,y,z,w) \, dx \, dy \, dz \, dw
  ```

### `\impliedby`

Produces a long leftward double arrow (<=) representing logical implication in the reverse direction (P is implied by Q).

- **Literal:** `P \impliedby Q`
- **Inline:** $P \impliedby Q$
- **Block:**

  ```math
  P \impliedby Q
  ```

### `\implies`

Produces a long rightward double arrow (=>) representing logical implication (P implies Q).

- **Literal:** `P \implies Q`
- **Inline:** $P \implies Q$
- **Block:**

  ```math
  P \implies Q
  ```

### `\injlim`

Produces the injective limit (direct limit) operator, typeset as "inj lim" in upright font with limits placed above and below in display style.

- **Literal:** `\injlim_{n \to \infty} A_n`
- **Inline:** $\injlim_{n \to \infty} A_n$
- **Block:**

  ```math
  \injlim_{n \to \infty} A_n
  ```

### `\intercal`

Produces the intercalation binary operator symbol, also used to denote the matrix transpose operation.

- **Literal:** `A^{\intercal}`
- **Inline:** $A^{\intercal}$
- **Block:**

  ```math
  A^{\intercal}
  ```

### `\lVert`

Produces the left double vertical bar delimiter, used as the opening side of a norm expression.

- **Literal:** `\lVert x \rVert`
- **Inline:** $\lVert x \rVert$
- **Block:**

  ```math
  \lVert x \rVert
  ```

### `\leadsto`

Produces a rightward squiggly arrow (leads-to), used to indicate a result, reduction, or informal implication.

- **Literal:** `a \leadsto b`
- **Inline:** $a \leadsto b$
- **Block:**

  ```math
  a \leadsto b
  ```

### `\leftarrowtail`

Produces a leftward arrow with a tail (hook), used to denote injective (one-to-one) functions.

- **Literal:** `f \leftarrowtail g`
- **Inline:** $f \leftarrowtail g$
- **Block:**

  ```math
  f \leftarrowtail g
  ```

### `\leftleftarrows`

Produces two parallel leftward arrows stacked vertically.

- **Literal:** `A \leftleftarrows B`
- **Inline:** $A \leftleftarrows B$
- **Block:**

  ```math
  A \leftleftarrows B
  ```

### `\leftrightarrows`

Produces a pair of arrows pointing left and right (one above the other), used to indicate bidirectional mappings.

- **Literal:** `A \leftrightarrows B`
- **Inline:** $A \leftrightarrows B$
- **Block:**

  ```math
  A \leftrightarrows B
  ```

### `\leftrightharpoons`

Produces a pair of harpoons pointing left and right (one above the other), commonly used in chemistry for equilibrium reactions.

- **Literal:** `A \leftrightharpoons B`
- **Inline:** $A \leftrightharpoons B$
- **Block:**

  ```math
  A \leftrightharpoons B
  ```

### `\leftrightsquigarrow`

Produces a bidirectional squiggly arrow (pointing both left and right), indicating a bidirectional informal relation.

- **Literal:** `A \leftrightsquigarrow B`
- **Inline:** $A \leftrightsquigarrow B$
- **Block:**

  ```math
  A \leftrightsquigarrow B
  ```

### `\leftthreetimes`

Produces the left semidirect product operator (left three-times symbol), a binary operator used in group theory.

- **Literal:** `A \leftthreetimes B`
- **Inline:** $A \leftthreetimes B$
- **Block:**

  ```math
  A \leftthreetimes B
  ```

### `\leqq`

Produces a less-than-or-equal-to symbol with a double horizontal bar below (variant of \leq).

- **Literal:** `a \leqq b`
- **Inline:** $a \leqq b$
- **Block:**

  ```math
  a \leqq b
  ```

### `\leqslant`

Produces a less-than-or-equal-to symbol with a slanted (not horizontal) bar below.

- **Literal:** `a \leqslant b`
- **Inline:** $a \leqslant b$
- **Block:**

  ```math
  a \leqslant b
  ```

### `\lessapprox`

Produces the less-than-or-approximately-equal-to relation symbol.

- **Literal:** `a \lessapprox b`
- **Inline:** $a \lessapprox b$
- **Block:**

  ```math
  a \lessapprox b
  ```

### `\lessdot`

Produces a less-than symbol with a dot (covered less-than relation).

- **Literal:** `a \lessdot b`
- **Inline:** $a \lessdot b$
- **Block:**

  ```math
  a \lessdot b
  ```

### `\lesseqgtr`

Produces a combined less-than, equal-to, and greater-than relation symbol.

- **Literal:** `a \lesseqgtr b`
- **Inline:** $a \lesseqgtr b$
- **Block:**

  ```math
  a \lesseqgtr b
  ```

### `\lesseqqgtr`

Produces a combined less-than, double-equal-to, and greater-than relation symbol (variant of \lesseqgtr).

- **Literal:** `a \lesseqqgtr b`
- **Inline:** $a \lesseqqgtr b$
- **Block:**

  ```math
  a \lesseqqgtr b
  ```

### `\lessgtr`

Produces the less-than-or-greater-than relation symbol.

- **Literal:** `a \lessgtr b`
- **Inline:** $a \lessgtr b$
- **Block:**

  ```math
  a \lessgtr b
  ```

### `\lesssim`

Produces the less-than-or-similar-to relation symbol (less-than with tilde).

- **Literal:** `a \lesssim b`
- **Inline:** $a \lesssim b$
- **Block:**

  ```math
  a \lesssim b
  ```

### `\lhd`

Produces a leftward-pointing triangle (left half diamond), used to denote a normal subgroup relation or left-pointing triangle.

- **Literal:** `H \lhd G`
- **Inline:** $H \lhd G$
- **Block:**

  ```math
  H \lhd G
  ```

### `\llcorner`

Produces a lower-left corner bracket delimiter, used for semantic corner notation.

- **Literal:** `\llcorner x \lrcorner`
- **Inline:** $\llcorner x \lrcorner$
- **Block:**

  ```math
  \llcorner x \lrcorner
  ```

### `\lll`

Produces the much-much-less-than relation symbol (triple less-than sign).

- **Literal:** `a \lll b`
- **Inline:** $a \lll b$
- **Block:**

  ```math
  a \lll b
  ```

### `\llless`

Produces the much-much-less-than relation symbol (triple less-than sign), an alias for \lll.

- **Literal:** `a \llless b`
- **Inline:** $a \llless b$
- **Block:**

  ```math
  a \llless b
  ```

### `\lnapprox`

Produces the less-than-and-not-approximately-equal-to relation symbol.

- **Literal:** `a \lnapprox b`
- **Inline:** $a \lnapprox b$
- **Block:**

  ```math
  a \lnapprox b
  ```

### `\lneq`

Produces the less-than-and-not-equal-to relation symbol.

- **Literal:** `a \lneq b`
- **Inline:** $a \lneq b$
- **Block:**

  ```math
  a \lneq b
  ```

### `\lneqq`

Produces the less-than-and-not-double-equal-to relation symbol (strict less-than with double negated equality).

- **Literal:** `a \lneqq b`
- **Inline:** $a \lneqq b$
- **Block:**

  ```math
  a \lneqq b
  ```

### `\lnsim`

Produces the less-than-and-not-similar-to relation symbol.

- **Literal:** `a \lnsim b`
- **Inline:** $a \lnsim b$
- **Block:**

  ```math
  a \lnsim b
  ```

### `\looparrowleft`

Produces a leftward arrow with a loop (circular tail), indicating a cyclic or looping relationship.

- **Literal:** `A \looparrowleft B`
- **Inline:** $A \looparrowleft B$
- **Block:**

  ```math
  A \looparrowleft B
  ```

### `\looparrowright`

Produces a rightward arrow with a loop (circular tail), indicating a cyclic or looping relationship.

- **Literal:** `A \looparrowright B`
- **Inline:** $A \looparrowright B$
- **Block:**

  ```math
  A \looparrowright B
  ```

### `\lozenge`

Produces a lozenge (diamond) shape symbol, used as a generic math symbol or in modal logic.

- **Literal:** `\lozenge A`
- **Inline:** $\lozenge A$
- **Block:**

  ```math
  \lozenge A
  ```

### `\lrcorner`

Produces a lower-right corner bracket delimiter, used for semantic corner notation.

- **Literal:** `\llcorner x \lrcorner`
- **Inline:** $\llcorner x \lrcorner$
- **Block:**

  ```math
  \llcorner x \lrcorner
  ```

### `\ltimes`

Produces the left semidirect product binary operator (left bowtie with times), used in group theory for semidirect products.

- **Literal:** `G \ltimes H`
- **Inline:** $G \ltimes H$
- **Block:**

  ```math
  G \ltimes H
  ```

### `\lvert`

Produces the left vertical bar delimiter, used as the opening side of an absolute value or norm expression.

- **Literal:** `\lvert x \rvert`
- **Inline:** $\lvert x \rvert$
- **Block:**

  ```math
  \lvert x \rvert
  ```

### `\lvertneqq`

Less than or equal to with a vertical bar; a variant of 'less than but not equal to' using the double-equal form.

- **Literal:** `a \lvertneqq b`
- **Inline:** $a \lvertneqq b$
- **Block:**

  ```math
  a \lvertneqq b
  ```

### `\maltese`

Produces the Maltese cross symbol.

- **Literal:** `\maltese`
- **Inline:** $\maltese$
- **Block:**

  ```math
  \maltese
  ```

### `\mathring`

Places a ring accent (small circle) above its argument in math mode.

- **Literal:** `\mathring{a}`
- **Inline:** $\mathring{a}$
- **Block:**

  ```math
  \mathring{a}
  ```

### `\measuredangle`

Produces the measured angle symbol (arc over angle symbol).

- **Literal:** `\measuredangle ABC`
- **Inline:** $\measuredangle ABC$
- **Block:**

  ```math
  \measuredangle ABC
  ```

### `\mho`

Produces the mho symbol, the unit of electrical conductance (inverted ohm symbol).

- **Literal:** `1\,\mho`
- **Inline:** $1\,\mho$
- **Block:**

  ```math
  1\,\mho
  ```

### `\multimap`

Produces the multimap arrow symbol, used in linear logic to denote linear implication.

- **Literal:** `A \multimap B`
- **Inline:** $A \multimap B$
- **Block:**

  ```math
  A \multimap B
  ```

### `\nLeftarrow`

Produces a negated (crossed-out) double left arrow.

- **Literal:** `A \nLeftarrow B`
- **Inline:** $A \nLeftarrow B$
- **Block:**

  ```math
  A \nLeftarrow B
  ```

### `\nLeftrightarrow`

Produces a negated (crossed-out) double left-right arrow.

- **Literal:** `A \nLeftrightarrow B`
- **Inline:** $A \nLeftrightarrow B$
- **Block:**

  ```math
  A \nLeftrightarrow B
  ```

### `\nRightarrow`

Produces a negated (crossed-out) double right arrow.

- **Literal:** `A \nRightarrow B`
- **Inline:** $A \nRightarrow B$
- **Block:**

  ```math
  A \nRightarrow B
  ```

### `\nVDash`

Negated double-line double-stroke 'forces' relation symbol.

- **Literal:** `A \nVDash B`
- **Inline:** $A \nVDash B$
- **Block:**

  ```math
  A \nVDash B
  ```

### `\nVdash`

Negated double-line 'proves' relation symbol (not forces).

- **Literal:** `A \nVdash B`
- **Inline:** $A \nVdash B$
- **Block:**

  ```math
  A \nVdash B
  ```

### `\ncong`

Produces the 'not congruent to' relation symbol.

- **Literal:** `a \ncong b`
- **Inline:** $a \ncong b$
- **Block:**

  ```math
  a \ncong b
  ```

### `\negmedspace`

Produces a negative medium space (-4/18 em), backing up by a medium amount. Useful for fine-tuning math spacing.

- **Literal:** `a\negmedspace b`
- **Inline:** $a\negmedspace b$
- **Block:**

  ```math
  a\negmedspace b
  ```

### `\negthickspace`

Produces a negative thick space (-5/18 em), backing up by a thick amount. Useful for fine-tuning math spacing.

- **Literal:** `a\negthickspace b`
- **Inline:** $a\negthickspace b$
- **Block:**

  ```math
  a\negthickspace b
  ```

### `\nexists`

Produces the 'does not exist' quantifier symbol (negated existential quantifier).

- **Literal:** `\nexists x \in S`
- **Inline:** $\nexists x \in S$
- **Block:**

  ```math
  \nexists x \in S
  ```

### `\ngeq`

Produces the 'not greater than or equal to' relation symbol.

- **Literal:** `a \ngeq b`
- **Inline:** $a \ngeq b$
- **Block:**

  ```math
  a \ngeq b
  ```

### `\ngeqq`

Produces the 'not greater than or equal to' relation using the double-bar equal variant.

- **Literal:** `a \ngeqq b`
- **Inline:** $a \ngeqq b$
- **Block:**

  ```math
  a \ngeqq b
  ```

### `\ngeqslant`

Produces the 'not greater than or equal to' relation using the slanted equal variant.

- **Literal:** `a \ngeqslant b`
- **Inline:** $a \ngeqslant b$
- **Block:**

  ```math
  a \ngeqslant b
  ```

### `\ngtr`

Produces the 'not greater than' relation symbol.

- **Literal:** `a \ngtr b`
- **Inline:** $a \ngtr b$
- **Block:**

  ```math
  a \ngtr b
  ```

### `\nleftarrow`

Produces a negated (crossed-out) left arrow.

- **Literal:** `A \nleftarrow B`
- **Inline:** $A \nleftarrow B$
- **Block:**

  ```math
  A \nleftarrow B
  ```

### `\nleftrightarrow`

Produces a negated (crossed-out) left-right arrow.

- **Literal:** `A \nleftrightarrow B`
- **Inline:** $A \nleftrightarrow B$
- **Block:**

  ```math
  A \nleftrightarrow B
  ```

### `\nleq`

Produces the 'not less than or equal to' relation symbol.

- **Literal:** `a \nleq b`
- **Inline:** $a \nleq b$
- **Block:**

  ```math
  a \nleq b
  ```

### `\nleqq`

Produces the 'not less than or equal to' relation using the double-bar equal variant.

- **Literal:** `a \nleqq b`
- **Inline:** $a \nleqq b$
- **Block:**

  ```math
  a \nleqq b
  ```

### `\nleqslant`

Produces the 'not less than or equal to' relation using the slanted equal variant.

- **Literal:** `a \nleqslant b`
- **Inline:** $a \nleqslant b$
- **Block:**

  ```math
  a \nleqslant b
  ```

### `\nless`

Produces the 'not less than' relation symbol.

- **Literal:** `a \nless b`
- **Inline:** $a \nless b$
- **Block:**

  ```math
  a \nless b
  ```

### `\nmid`

Produces the 'does not divide' relation symbol.

- **Literal:** `3 \nmid 7`
- **Inline:** $3 \nmid 7$
- **Block:**

  ```math
  3 \nmid 7
  ```

### `\nobreakspace`

Inserts a non-breaking space that prevents a line break at that position.

- **Literal:** `a\nobreakspace b`
- **Inline:** $a\nobreakspace b$
- **Block:**

  ```math
  a\nobreakspace b
  ```

### `\notag`

Suppresses the equation tag/number for a specific line within a numbered equation environment such as align or gather.

- **Literal:** `\begin{align} a &= b \notag \\ c &= d \end{align}`
- **Inline:** $\begin{align} a &= b \notag \\ c &= d \end{align}$
- **Block:**

  ```math
  \begin{align} a &= b \notag \\ c &= d \end{align}
  ```

### `\nparallel`

Produces the 'not parallel' relation symbol.

- **Literal:** `AB \nparallel CD`
- **Inline:** $AB \nparallel CD$
- **Block:**

  ```math
  AB \nparallel CD
  ```

### `\nprec`

Produces the 'does not precede' relation symbol.

- **Literal:** `a \nprec b`
- **Inline:** $a \nprec b$
- **Block:**

  ```math
  a \nprec b
  ```

### `\npreceq`

Produces the 'does not precede or equal' relation symbol.

- **Literal:** `a \npreceq b`
- **Inline:** $a \npreceq b$
- **Block:**

  ```math
  a \npreceq b
  ```

### `\nrightarrow`

Produces a negated (crossed-out) right arrow.

- **Literal:** `A \nrightarrow B`
- **Inline:** $A \nrightarrow B$
- **Block:**

  ```math
  A \nrightarrow B
  ```

### `\nshortmid`

Produces the 'not short mid' (does not divide, short form) relation symbol.

- **Literal:** `a \nshortmid b`
- **Inline:** $a \nshortmid b$
- **Block:**

  ```math
  a \nshortmid b
  ```

### `\nshortparallel`

Produces the 'not short parallel' relation symbol.

- **Literal:** `a \nshortparallel b`
- **Inline:** $a \nshortparallel b$
- **Block:**

  ```math
  a \nshortparallel b
  ```

### `\nsim`

Produces the 'not similar to' relation symbol.

- **Literal:** `a \nsim b`
- **Inline:** $a \nsim b$
- **Block:**

  ```math
  a \nsim b
  ```

### `\nsubseteq`

Produces the 'not a subset of or equal to' relation symbol.

- **Literal:** `A \nsubseteq B`
- **Inline:** $A \nsubseteq B$
- **Block:**

  ```math
  A \nsubseteq B
  ```

### `\nsubseteqq`

Produces the 'not a subset of or equal to' relation using the double-bar equal variant.

- **Literal:** `A \nsubseteqq B`
- **Inline:** $A \nsubseteqq B$
- **Block:**

  ```math
  A \nsubseteqq B
  ```

### `\nsucc`

Produces the 'does not succeed' relation symbol.

- **Literal:** `a \nsucc b`
- **Inline:** $a \nsucc b$
- **Block:**

  ```math
  a \nsucc b
  ```

### `\nsucceq`

Produces the 'does not succeed or equal' relation symbol.

- **Literal:** `a \nsucceq b`
- **Inline:** $a \nsucceq b$
- **Block:**

  ```math
  a \nsucceq b
  ```

### `\nsupseteq`

Produces the 'not a superset of or equal to' relation symbol.

- **Literal:** `A \nsupseteq B`
- **Inline:** $A \nsupseteq B$
- **Block:**

  ```math
  A \nsupseteq B
  ```

### `\nsupseteqq`

Produces the 'not a superset of or equal to' relation using the double-bar equal variant.

- **Literal:** `A \nsupseteqq B`
- **Inline:** $A \nsupseteqq B$
- **Block:**

  ```math
  A \nsupseteqq B
  ```

### `\ntriangleleft`

Produces the 'not normal subgroup of' (not triangle left) relation symbol.

- **Literal:** `H \ntriangleleft G`
- **Inline:** $H \ntriangleleft G$
- **Block:**

  ```math
  H \ntriangleleft G
  ```

### `\ntrianglelefteq`

Produces the 'not normal subgroup of or equal' (not triangle left equal) relation symbol.

- **Literal:** `H \ntrianglelefteq G`
- **Inline:** $H \ntrianglelefteq G$
- **Block:**

  ```math
  H \ntrianglelefteq G
  ```

### `\ntriangleright`

Produces the 'does not contain as normal subgroup' (not triangle right) relation symbol.

- **Literal:** `G \ntriangleright H`
- **Inline:** $G \ntriangleright H$
- **Block:**

  ```math
  G \ntriangleright H
  ```

### `\ntrianglerighteq`

Produces the 'does not contain as normal subgroup or equal' (not triangle right equal) relation symbol.

- **Literal:** `G \ntrianglerighteq H`
- **Inline:** $G \ntrianglerighteq H$
- **Block:**

  ```math
  G \ntrianglerighteq H
  ```

### `\nvDash`

Produces the 'does not satisfy' or 'does not model' relation symbol (negated double turnstile).

- **Literal:** `\mathcal{M} \nvDash \phi`
- **Inline:** $\mathcal{M} \nvDash \phi$
- **Block:**

  ```math
  \mathcal{M} \nvDash \phi
  ```

### `\nvdash`

Produces the 'does not prove' or 'does not force' relation symbol (negated turnstile).

- **Literal:** `\Gamma \nvdash \phi`
- **Inline:** $\Gamma \nvdash \phi$
- **Block:**

  ```math
  \Gamma \nvdash \phi
  ```

### `\operatorname`

Typesets a custom multi-letter operator name in roman (upright) font with proper math spacing. The starred form \operatorname* places limits underneath in display style.

- **Literal:** `\operatorname{myOp}(x)`
- **Inline:** $\operatorname{myOp}(x)$
- **Block:**

  ```math
  \operatorname{myOp}(x)
  ```

### `\pitchfork`

Pitchfork relation symbol, used to denote proper intersection or transversality.

- **Literal:** `M \pitchfork N`
- **Inline:** $M \pitchfork N$
- **Block:**

  ```math
  M \pitchfork N
  ```

### `\precapprox`

Precedes approximately relation symbol.

- **Literal:** `a \precapprox b`
- **Inline:** $a \precapprox b$
- **Block:**

  ```math
  a \precapprox b
  ```

### `\preccurlyeq`

Precedes or curly-equals relation symbol.

- **Literal:** `a \preccurlyeq b`
- **Inline:** $a \preccurlyeq b$
- **Block:**

  ```math
  a \preccurlyeq b
  ```

### `\precnapprox`

Precedes but not approximately equal relation symbol (negated precapprox).

- **Literal:** `a \precnapprox b`
- **Inline:** $a \precnapprox b$
- **Block:**

  ```math
  a \precnapprox b
  ```

### `\precneqq`

Precedes but not double-equals relation symbol.

- **Literal:** `a \precneqq b`
- **Inline:** $a \precneqq b$
- **Block:**

  ```math
  a \precneqq b
  ```

### `\precnsim`

Precedes but not similar relation symbol.

- **Literal:** `a \precnsim b`
- **Inline:** $a \precnsim b$
- **Block:**

  ```math
  a \precnsim b
  ```

### `\precsim`

Precedes or similar to relation symbol.

- **Literal:** `a \precsim b`
- **Inline:** $a \precsim b$
- **Block:**

  ```math
  a \precsim b
  ```

### `\projlim`

Projective limit operator, rendered in roman font. Supports \limits and \nolimits for controlling placement of subscripts.

- **Literal:** `\projlim_{n \to \infty} X_n`
- **Inline:** $\projlim_{n \to \infty} X_n$
- **Block:**

  ```math
  \projlim_{n \to \infty} X_n
  ```

### `\rVert`

Right double vertical bar delimiter, used as the closing delimiter for norm expressions.

- **Literal:** `\left\| x \right\rVert`
- **Inline:** $\left\| x \right\rVert$
- **Block:**

  ```math
  \left\| x \right\rVert
  ```

### `\restriction`

Function restriction symbol (upward-pointing harpoon), denoting the restriction of a function to a subset of its domain.

- **Literal:** `f \restriction_A`
- **Inline:** $f \restriction_A$
- **Block:**

  ```math
  f \restriction_A
  ```

### `\rhd`

Right-pointing (unlabeled) triangle, used as a binary operator (right normal subgroup or group action).

- **Literal:** `G \rhd H`
- **Inline:** $G \rhd H$
- **Block:**

  ```math
  G \rhd H
  ```

### `\rightarrowtail`

Right arrow with a tail (hook), commonly used to denote injective (one-to-one) functions.

- **Literal:** `f: A \rightarrowtail B`
- **Inline:** $f: A \rightarrowtail B$
- **Block:**

  ```math
  f: A \rightarrowtail B
  ```

### `\rightleftarrows`

Paired arrows pointing right and left (right above left), used to indicate a two-way relation or equivalence.

- **Literal:** `A \rightleftarrows B`
- **Inline:** $A \rightleftarrows B$
- **Block:**

  ```math
  A \rightleftarrows B
  ```

### `\rightleftharpoons`

Paired harpoons pointing right and left, commonly used to denote chemical equilibrium reactions.

- **Literal:** `A \rightleftharpoons B`
- **Inline:** $A \rightleftharpoons B$
- **Block:**

  ```math
  A \rightleftharpoons B
  ```

### `\rightrightarrows`

Double right arrows (two parallel arrows pointing right), used in category theory and topology.

- **Literal:** `A \rightrightarrows B`
- **Inline:** $A \rightrightarrows B$
- **Block:**

  ```math
  A \rightrightarrows B
  ```

### `\rightsquigarrow`

Right-pointing squiggly (wavy) arrow, often used to denote weak or informal reduction/implication.

- **Literal:** `A \rightsquigarrow B`
- **Inline:** $A \rightsquigarrow B$
- **Block:**

  ```math
  A \rightsquigarrow B
  ```

### `\rightthreetimes`

Right three-times binary operator (a star-like symbol with three branches pointing left).

- **Literal:** `a \rightthreetimes b`
- **Inline:** $a \rightthreetimes b$
- **Block:**

  ```math
  a \rightthreetimes b
  ```

### `\risingdotseq`

Rising-dot-sequence equality relation: equality with dots rising from left to right.

- **Literal:** `a \risingdotseq b`
- **Inline:** $a \risingdotseq b$
- **Block:**

  ```math
  a \risingdotseq b
  ```

### `\rtimes`

Right semidirect product binary operator (bowtie-like symbol open to the left).

- **Literal:** `G \rtimes H`
- **Inline:** $G \rtimes H$
- **Block:**

  ```math
  G \rtimes H
  ```

### `\rvert`

Right vertical bar delimiter, used as the closing delimiter for absolute value expressions. Treated as class CLOSE for proper spacing.

- **Literal:** `\left| \frac{a}{b} \right\rvert`
- **Inline:** $\left| \frac{a}{b} \right\rvert$
- **Block:**

  ```math
  \left| \frac{a}{b} \right\rvert
  ```

### `\shortmid`

Short vertical bar relation symbol (smaller variant of \mid), used for divisibility or conditionality.

- **Literal:** `a \shortmid b`
- **Inline:** $a \shortmid b$
- **Block:**

  ```math
  a \shortmid b
  ```

### `\shortparallel`

Short parallel lines relation symbol (smaller variant of \parallel).

- **Literal:** `a \shortparallel b`
- **Inline:** $a \shortparallel b$
- **Block:**

  ```math
  a \shortparallel b
  ```

### `\shoveleft`

Forces a line in the multline environment to be left-aligned instead of centered.

- **Literal:** `\begin{multline} a + b \\ \shoveleft{c + d} \\ e + f \end{multline}`
- **Inline:** $\begin{multline} a + b \\ \shoveleft{c + d} \\ e + f \end{multline}$
- **Block:**

  ```math
  \begin{multline} a + b \\ \shoveleft{c + d} \\ e + f \end{multline}
  ```

### `\shoveright`

Forces a line in the multline environment to be right-aligned instead of centered.

- **Literal:** `\begin{multline} a + b \\ \shoveright{c + d} \\ e + f \end{multline}`
- **Inline:** $\begin{multline} a + b \\ \shoveright{c + d} \\ e + f \end{multline}$
- **Block:**

  ```math
  \begin{multline} a + b \\ \shoveright{c + d} \\ e + f \end{multline}
  ```

### `\sideset`

Places subscripts and superscripts on both sides of a large operator (e.g. a summation symbol). Takes two groups of scripts (left and right) and the operator.

- **Literal:** `\sideset{_a^b}{_c^d}\sum`
- **Inline:** $\sideset{_a^b}{_c^d}\sum$
- **Block:**

  ```math
  \sideset{_a^b}{_c^d}\sum
  ```

### `\smallfrown`

Small frown (concave-down arc) relation symbol, a smaller variant of \frown.

- **Literal:** `a \smallfrown b`
- **Inline:** $a \smallfrown b$
- **Block:**

  ```math
  a \smallfrown b
  ```

### `\smallsetminus`

Small set difference operator, a smaller variant of \setminus.

- **Literal:** `A \smallsetminus B`
- **Inline:** $A \smallsetminus B$
- **Block:**

  ```math
  A \smallsetminus B
  ```

### `\smallsmile`

Small smile (concave-up arc) relation symbol, a smaller variant of \smile.

- **Literal:** `a \smallsmile b`
- **Inline:** $a \smallsmile b$
- **Block:**

  ```math
  a \smallsmile b
  ```

### `\sphericalangle`

Spherical angle symbol, used in geometry.

- **Literal:** `\sphericalangle ABC`
- **Inline:** $\sphericalangle ABC$
- **Block:**

  ```math
  \sphericalangle ABC
  ```

### `\sqsubset`

Square subset relation symbol (strict square subset).

- **Literal:** `A \sqsubset B`
- **Inline:** $A \sqsubset B$
- **Block:**

  ```math
  A \sqsubset B
  ```

### `\sqsupset`

Square superset relation symbol (strict square superset).

- **Literal:** `A \sqsupset B`
- **Inline:** $A \sqsupset B$
- **Block:**

  ```math
  A \sqsupset B
  ```

### `\square`

Open square symbol, used as a proof-end marker (QED box) or in modal logic.

- **Literal:** `\square`
- **Inline:** $\square$
- **Block:**

  ```math
  \square
  ```

### `\subseteqq`

Subset-or-double-equals relation symbol.

- **Literal:** `A \subseteqq B`
- **Inline:** $A \subseteqq B$
- **Block:**

  ```math
  A \subseteqq B
  ```

### `\subsetneq`

Strict subset (proper subset with not-equal slash) relation symbol.

- **Literal:** `A \subsetneq B`
- **Inline:** $A \subsetneq B$
- **Block:**

  ```math
  A \subsetneq B
  ```

### `\subsetneqq`

Strict subset with negated double-equals relation symbol.

- **Literal:** `A \subsetneqq B`
- **Inline:** $A \subsetneqq B$
- **Block:**

  ```math
  A \subsetneqq B
  ```

### `\substack`

Creates a vertically stacked arrangement of multiple lines, typically used for multi-condition subscripts or superscripts under large operators.

- **Literal:** `\sum_{\substack{0<i<m\\0<j<n}} M_{ij}`
- **Inline:** $\sum_{\substack{0<i<m\\0<j<n}} M_{ij}$
- **Block:**

  ```math
  \sum_{\substack{0<i<m\\0<j<n}} M_{ij}
  ```

### `\succapprox`

Succeeds approximately relation symbol.

- **Literal:** `a \succapprox b`
- **Inline:** $a \succapprox b$
- **Block:**

  ```math
  a \succapprox b
  ```

### `\succcurlyeq`

Succeeds or curly-equals relation symbol.

- **Literal:** `a \succcurlyeq b`
- **Inline:** $a \succcurlyeq b$
- **Block:**

  ```math
  a \succcurlyeq b
  ```

### `\succnapprox`

Succeeds but not approximately equal relation symbol (negated succapprox).

- **Literal:** `a \succnapprox b`
- **Inline:** $a \succnapprox b$
- **Block:**

  ```math
  a \succnapprox b
  ```

### `\succneqq`

Succeeds but not equivalent (not double-equal): strict successor relation that is not a double equality.

- **Literal:** `a \succneqq b`
- **Inline:** $a \succneqq b$
- **Block:**

  ```math
  a \succneqq b
  ```

### `\succnsim`

Succeeds but not similar: successor relation that is not similar.

- **Literal:** `a \succnsim b`
- **Inline:** $a \succnsim b$
- **Block:**

  ```math
  a \succnsim b
  ```

### `\succsim`

Succeeds or is similar to: ordering relation combining successor and similarity.

- **Literal:** `a \succsim b`
- **Inline:** $a \succsim b$
- **Block:**

  ```math
  a \succsim b
  ```

### `\supseteqq`

Superset of or equal to (double-equal variant): superset relation with double-line equality.

- **Literal:** `A \supseteqq B`
- **Inline:** $A \supseteqq B$
- **Block:**

  ```math
  A \supseteqq B
  ```

### `\supsetneq`

Proper superset (not equal): superset relation that excludes equality.

- **Literal:** `A \supsetneq B`
- **Inline:** $A \supsetneq B$
- **Block:**

  ```math
  A \supsetneq B
  ```

### `\supsetneqq`

Proper superset not double-equal: superset relation excluding double-line equality.

- **Literal:** `A \supsetneqq B`
- **Inline:** $A \supsetneqq B$
- **Block:**

  ```math
  A \supsetneqq B
  ```

### `\tag`

Adds a custom tag (label) to an equation in a display environment. The tag appears in parentheses on the right side. Use \tag*{} to suppress the parentheses.

- **Literal:** `\tag{3.1} x + y = z`
- **Inline:** $\tag{3.1} x + y = z$
- **Block:**

  ```math
  \tag{3.1} x + y = z
  ```

### `\tbinom`

Text-style binomial coefficient: produces a binomial (n choose k) rendered in the smaller text style rather than display style.

- **Literal:** `\tbinom{n}{k}`
- **Inline:** $\tbinom{n}{k}$
- **Block:**

  ```math
  \tbinom{n}{k}
  ```

### `\tfrac`

Text-style fraction: like \frac but forces text style (smaller), suitable for inline use.

- **Literal:** `\tfrac{a}{b}`
- **Inline:** $\tfrac{a}{b}$
- **Block:**

  ```math
  \tfrac{a}{b}
  ```

### `\therefore`

Therefore symbol: three dots arranged in an upward triangle, used in logical arguments to mean 'therefore'.

- **Literal:** `P \therefore Q`
- **Inline:** $P \therefore Q$
- **Block:**

  ```math
  P \therefore Q
  ```

### `\thickapprox`

Thick approximately equal relation: a bolder/thicker version of \approx.

- **Literal:** `a \thickapprox b`
- **Inline:** $a \thickapprox b$
- **Block:**

  ```math
  a \thickapprox b
  ```

### `\thicksim`

Thick similar relation: a bolder/thicker version of \sim.

- **Literal:** `a \thicksim b`
- **Inline:** $a \thicksim b$
- **Block:**

  ```math
  a \thicksim b
  ```

### `\triangledown`

Open downward-pointing triangle symbol.

- **Literal:** `\triangledown`
- **Inline:** $\triangledown$
- **Block:**

  ```math
  \triangledown
  ```

### `\trianglelefteq`

Triangle left equal: a relation combining the left normal subgroup symbol with equality (normal subgroup or equal).

- **Literal:** `N \trianglelefteq G`
- **Inline:** $N \trianglelefteq G$
- **Block:**

  ```math
  N \trianglelefteq G
  ```

### `\triangleq`

Triangle-equals relation: equals sign with a triangle on top, denoting definition by equality.

- **Literal:** `x \triangleq y`
- **Inline:** $x \triangleq y$
- **Block:**

  ```math
  x \triangleq y
  ```

### `\trianglerighteq`

Triangle right equal: a relation combining the right normal subgroup symbol with equality (normal supergroup or equal).

- **Literal:** `G \trianglerighteq N`
- **Inline:** $G \trianglerighteq N$
- **Block:**

  ```math
  G \trianglerighteq N
  ```

### `\twoheadleftarrow`

Leftward arrow with two arrowheads (double-headed left arrow), often used for surjective maps.

- **Literal:** `A \twoheadleftarrow B`
- **Inline:** $A \twoheadleftarrow B$
- **Block:**

  ```math
  A \twoheadleftarrow B
  ```

### `\twoheadrightarrow`

Rightward arrow with two arrowheads (double-headed right arrow), often used for surjective maps.

- **Literal:** `A \twoheadrightarrow B`
- **Inline:** $A \twoheadrightarrow B$
- **Block:**

  ```math
  A \twoheadrightarrow B
  ```

### `\ulcorner`

Upper-left corner bracket delimiter, used in Quine corners for quotation in logic.

- **Literal:** `\ulcorner \phi \urcorner`
- **Inline:** $\ulcorner \phi \urcorner$
- **Block:**

  ```math
  \ulcorner \phi \urcorner
  ```

### `\unlhd`

Normal subgroup or equal: left triangle with underline, denoting a normal subgroup or equal relation.

- **Literal:** `N \unlhd G`
- **Inline:** $N \unlhd G$
- **Block:**

  ```math
  N \unlhd G
  ```

### `\unrhd`

Normal supergroup or equal: right triangle with underline, denoting a normal supergroup or equal relation.

- **Literal:** `G \unrhd N`
- **Inline:** $G \unrhd N$
- **Block:**

  ```math
  G \unrhd N
  ```

### `\upharpoonleft`

Upward harpoon with barb on the left side.

- **Literal:** `\upharpoonleft`
- **Inline:** $\upharpoonleft$
- **Block:**

  ```math
  \upharpoonleft
  ```

### `\upharpoonright`

Upward harpoon with barb on the right side.

- **Literal:** `\upharpoonright`
- **Inline:** $\upharpoonright$
- **Block:**

  ```math
  \upharpoonright
  ```

### `\upuparrows`

Two upward-pointing arrows side by side.

- **Literal:** `\upuparrows`
- **Inline:** $\upuparrows$
- **Block:**

  ```math
  \upuparrows
  ```

### `\urcorner`

Upper-right corner bracket delimiter, used in Quine corners for quotation in logic.

- **Literal:** `\ulcorner \phi \urcorner`
- **Inline:** $\ulcorner \phi \urcorner$
- **Block:**

  ```math
  \ulcorner \phi \urcorner
  ```

### `\vDash`

Double turnstile symbol, read as 'models' or 'satisfies' in logic.

- **Literal:** `M \vDash \phi`
- **Inline:** $M \vDash \phi$
- **Block:**

  ```math
  M \vDash \phi
  ```

### `\varDelta`

Variant (italic) uppercase Greek letter Delta.

- **Literal:** `\varDelta`
- **Inline:** $\varDelta$
- **Block:**

  ```math
  \varDelta
  ```

### `\varGamma`

Variant (italic) uppercase Greek letter Gamma.

- **Literal:** `\varGamma`
- **Inline:** $\varGamma$
- **Block:**

  ```math
  \varGamma
  ```

### `\varLambda`

Variant (italic) uppercase Greek letter Lambda.

- **Literal:** `\varLambda`
- **Inline:** $\varLambda$
- **Block:**

  ```math
  \varLambda
  ```

### `\varOmega`

Variant (italic) uppercase Greek letter Omega.

- **Literal:** `\varOmega`
- **Inline:** $\varOmega$
- **Block:**

  ```math
  \varOmega
  ```

### `\varPhi`

Variant (italic) uppercase Greek letter Phi.

- **Literal:** `\varPhi`
- **Inline:** $\varPhi$
- **Block:**

  ```math
  \varPhi
  ```

### `\varPi`

Variant (italic) uppercase Greek letter Pi.

- **Literal:** `\varPi`
- **Inline:** $\varPi$
- **Block:**

  ```math
  \varPi
  ```

### `\varPsi`

Variant (italic) uppercase Greek letter Psi.

- **Literal:** `\varPsi`
- **Inline:** $\varPsi$
- **Block:**

  ```math
  \varPsi
  ```

### `\varSigma`

Variant (italic) uppercase Greek letter Sigma.

- **Literal:** `\varSigma`
- **Inline:** $\varSigma$
- **Block:**

  ```math
  \varSigma
  ```

### `\varTheta`

Variant form of the uppercase Greek letter Theta.

- **Literal:** `\varTheta`
- **Inline:** $\varTheta$
- **Block:**

  ```math
  \varTheta
  ```

### `\varUpsilon`

Variant form of the uppercase Greek letter Upsilon.

- **Literal:** `\varUpsilon`
- **Inline:** $\varUpsilon$
- **Block:**

  ```math
  \varUpsilon
  ```

### `\varXi`

Variant form of the uppercase Greek letter Xi.

- **Literal:** `\varXi`
- **Inline:** $\varXi$
- **Block:**

  ```math
  \varXi
  ```

### `\varinjlim`

Variant injective limit operator: displays as 'lim' with a rightward arrow, used for direct limits in category theory.

- **Literal:** `\varinjlim_{i} A_i`
- **Inline:** $\varinjlim_{i} A_i$
- **Block:**

  ```math
  \varinjlim_{i} A_i
  ```

### `\varkappa`

Variant lowercase Greek letter kappa (script kappa).

- **Literal:** `\varkappa`
- **Inline:** $\varkappa$
- **Block:**

  ```math
  \varkappa
  ```

### `\varliminf`

Variant limit inferior operator: displays as 'lim' with an underline, used for the limit inferior (liminf).

- **Literal:** `\varliminf_{n \to \infty} a_n`
- **Inline:** $\varliminf_{n \to \infty} a_n$
- **Block:**

  ```math
  \varliminf_{n \to \infty} a_n
  ```

### `\varlimsup`

Variant limit superior operator: displays as 'lim' with an overline, used for the limit superior (limsup).

- **Literal:** `\varlimsup_{n \to \infty} a_n`
- **Inline:** $\varlimsup_{n \to \infty} a_n$
- **Block:**

  ```math
  \varlimsup_{n \to \infty} a_n
  ```

### `\varnothing`

Variant empty set symbol: a circle with a diagonal slash, visually distinct from \emptyset.

- **Literal:** `A \cap B = \varnothing`
- **Inline:** $A \cap B = \varnothing$
- **Block:**

  ```math
  A \cap B = \varnothing
  ```

### `\varprojlim`

Variant projective limit operator: displays as 'lim' with a leftward arrow, used for inverse/projective limits in category theory.

- **Literal:** `\varprojlim_{i} A_i`
- **Inline:** $\varprojlim_{i} A_i$
- **Block:**

  ```math
  \varprojlim_{i} A_i
  ```

### `\varpropto`

Variant proportional to: a looped variant of the proportional-to symbol.

- **Literal:** `y \varpropto x`
- **Inline:** $y \varpropto x$
- **Block:**

  ```math
  y \varpropto x
  ```

### `\varsubsetneq`

Variant proper subset (not equal): variant form of the strict subset relation excluding equality.

- **Literal:** `A \varsubsetneq B`
- **Inline:** $A \varsubsetneq B$
- **Block:**

  ```math
  A \varsubsetneq B
  ```

### `\varsubsetneqq`

Variant proper subset not double-equal: variant strict subset excluding double-line equality.

- **Literal:** `A \varsubsetneqq B`
- **Inline:** $A \varsubsetneqq B$
- **Block:**

  ```math
  A \varsubsetneqq B
  ```

### `\varsupsetneq`

Variant proper superset (not equal): variant form of the strict superset relation excluding equality.

- **Literal:** `A \varsupsetneq B`
- **Inline:** $A \varsupsetneq B$
- **Block:**

  ```math
  A \varsupsetneq B
  ```

### `\varsupsetneqq`

Variant proper superset not double-equal: variant strict superset excluding double-line equality.

- **Literal:** `A \varsupsetneqq B`
- **Inline:** $A \varsupsetneqq B$
- **Block:**

  ```math
  A \varsupsetneqq B
  ```

### `\vartriangle`

Open upward-pointing triangle symbol, usable as a binary operator or relation.

- **Literal:** `A \vartriangle B`
- **Inline:** $A \vartriangle B$
- **Block:**

  ```math
  A \vartriangle B
  ```

### `\vartriangleleft`

Open left-pointing triangle, used as a normal-subgroup-of or similar relation.

- **Literal:** `N \vartriangleleft G`
- **Inline:** $N \vartriangleleft G$
- **Block:**

  ```math
  N \vartriangleleft G
  ```

### `\vartriangleright`

Open right-pointing triangle, used as a contains-as-normal-subgroup or similar relation.

- **Literal:** `G \vartriangleright N`
- **Inline:** $G \vartriangleright N$
- **Block:**

  ```math
  G \vartriangleright N
  ```

### `\veebar`

Exclusive-or (XOR) binary operator, a vee with a bar through it.

- **Literal:** `A \veebar B`
- **Inline:** $A \veebar B$
- **Block:**

  ```math
  A \veebar B
  ```

### `\xleftarrow`

Extensible left arrow that stretches to fit its label(s). Optional argument places text below the arrow; required argument places text above.

- **Literal:** `A \xleftarrow[n=0]{\text{maps to}} B`
- **Inline:** $A \xleftarrow[n=0]{\text{maps to}} B$
- **Block:**

  ```math
  A \xleftarrow[n=0]{\text{maps to}} B
  ```

### `\xrightarrow`

Extensible right arrow that stretches to fit its label(s). Optional argument places text below the arrow; required argument places text above.

- **Literal:** `A \xrightarrow{f} B`
- **Inline:** $A \xrightarrow{f} B$
- **Block:**

  ```math
  A \xrightarrow{f} B
  ```

### `\yen`

Yen currency sign (Japanese yen / Chinese yuan).

- **Literal:** `\yen 100`
- **Inline:** $\yen 100$
- **Block:**

  ```math
  \yen 100
  ```

### `align`

Multi-line equation environment that aligns equations at ampersand (&) markers. Each line is automatically numbered.

- **Literal:** `\begin{align} a &= b \\ c &= d \end{align}`
- **Inline:** $\begin{align} a &= b \\ c &= d \end{align}$
- **Block:**

  ```math
  \begin{align} a &= b \\ c &= d \end{align}
  ```

### `align*`

Multi-line equation environment that aligns equations at ampersand (&) markers. Equation numbering is suppressed.

- **Literal:** `\begin{align*} a &= b \\ c &= d \end{align*}`
- **Inline:** $\begin{align*} a &= b \\ c &= d \end{align*}$
- **Block:**

  ```math
  \begin{align*} a &= b \\ c &= d \end{align*}
  ```

### `alignat`

Like align, but with explicit control over inter-column spacing. Requires one argument specifying the number of equation columns.

- **Literal:** `\begin{alignat}{2} x &= y & z &= w \end{alignat}`
- **Inline:** $\begin{alignat}{2} x &= y & z &= w \end{alignat}$
- **Block:**

  ```math
  \begin{alignat}{2} x &= y & z &= w \end{alignat}
  ```

### `alignat*`

Like alignat, but with equation numbering suppressed.

- **Literal:** `\begin{alignat*}{2} x &= y & z &= w \end{alignat*}`
- **Inline:** $\begin{alignat*}{2} x &= y & z &= w \end{alignat*}$
- **Block:**

  ```math
  \begin{alignat*}{2} x &= y & z &= w \end{alignat*}
  ```

### `aligned`

Inline variant of align for use inside other math environments. Aligns rows at ampersands without producing an independent display block.

- **Literal:** `\left.\begin{aligned} x &= 1 \\ y &= 2 \end{aligned}\right\}`
- **Inline:** $\left.\begin{aligned} x &= 1 \\ y &= 2 \end{aligned}\right\}$
- **Block:**

  ```math
  \left.\begin{aligned} x &= 1 \\ y &= 2 \end{aligned}\right\}
  ```

### `alignedat`

Inline variant of alignat for use inside other math environments. Requires a column-count argument.

- **Literal:** `\begin{alignedat}{2} x &= 1 & y &= 2 \end{alignedat}`
- **Inline:** $\begin{alignedat}{2} x &= 1 & y &= 2 \end{alignedat}$
- **Block:**

  ```math
  \begin{alignedat}{2} x &= 1 & y &= 2 \end{alignedat}
  ```

### `bmatrix`

Matrix environment with square bracket delimiters [ ].

- **Literal:** `\begin{bmatrix} a & b \\ c & d \end{bmatrix}`
- **Inline:** $\begin{bmatrix} a & b \\ c & d \end{bmatrix}$
- **Block:**

  ```math
  \begin{bmatrix} a & b \\ c & d \end{bmatrix}
  ```

### `cases`

Piecewise function environment that produces a left curly brace followed by rows with two columns (typically condition and value).

- **Literal:** `f(x) = \begin{cases} 1 & x > 0 \\ 0 & x \leq 0 \end{cases}`
- **Inline:** $f(x) = \begin{cases} 1 & x > 0 \\ 0 & x \leq 0 \end{cases}$
- **Block:**

  ```math
  f(x) = \begin{cases} 1 & x > 0 \\ 0 & x \leq 0 \end{cases}
  ```

### `eqnarray*`

Three-column equation array without line numbering. Deprecated in favor of align*.

- **Literal:** `\begin{eqnarray*} a &=& b \\ c &=& d \end{eqnarray*}`
- **Inline:** $\begin{eqnarray*} a &=& b \\ c &=& d \end{eqnarray*}$
- **Block:**

  ```math
  \begin{eqnarray*} a &=& b \\ c &=& d \end{eqnarray*}
  ```

### `equation*`

Single displayed equation without an equation number.

- **Literal:** `\begin{equation*} e^{i\pi} + 1 = 0 \end{equation*}`
- **Inline:** $\begin{equation*} e^{i\pi} + 1 = 0 \end{equation*}$
- **Block:**

  ```math
  \begin{equation*} e^{i\pi} + 1 = 0 \end{equation*}
  ```

### `flalign`

Like align, but the first column is flushed left and the last column is flushed right, spreading equations across the full text width.

- **Literal:** `\begin{flalign} a &= b & c &= d \end{flalign}`
- **Inline:** $\begin{flalign} a &= b & c &= d \end{flalign}$
- **Block:**

  ```math
  \begin{flalign} a &= b & c &= d \end{flalign}
  ```

### `flalign*`

Like flalign, but with equation numbering suppressed.

- **Literal:** `\begin{flalign*} a &= b & c &= d \end{flalign*}`
- **Inline:** $\begin{flalign*} a &= b & c &= d \end{flalign*}$
- **Block:**

  ```math
  \begin{flalign*} a &= b & c &= d \end{flalign*}
  ```

### `gather`

Displays multiple equations centered on consecutive lines with no alignment. Each line is automatically numbered.

- **Literal:** `\begin{gather} a = b \\ c = d \end{gather}`
- **Inline:** $\begin{gather} a = b \\ c = d \end{gather}$
- **Block:**

  ```math
  \begin{gather} a = b \\ c = d \end{gather}
  ```

### `gather*`

Displays multiple equations centered on consecutive lines with no alignment. Equation numbering is suppressed.

- **Literal:** `\begin{gather*} a = b \\ c = d \end{gather*}`
- **Inline:** $\begin{gather*} a = b \\ c = d \end{gather*}$
- **Block:**

  ```math
  \begin{gather*} a = b \\ c = d \end{gather*}
  ```

### `gathered`

Inline variant of gather for use inside other math environments. Centers multiple lines without generating a standalone display block.

- **Literal:** `\left.\begin{gathered} a = b \\ c = d \end{gathered}\right\}`
- **Inline:** $\left.\begin{gathered} a = b \\ c = d \end{gathered}\right\}$
- **Block:**

  ```math
  \left.\begin{gathered} a = b \\ c = d \end{gathered}\right\}
  ```

### `matrix`

Basic matrix environment with no surrounding delimiters. Rows separated by \\ and columns by &.

- **Literal:** `\begin{matrix} a & b \\ c & d \end{matrix}`
- **Inline:** $\begin{matrix} a & b \\ c & d \end{matrix}$
- **Block:**

  ```math
  \begin{matrix} a & b \\ c & d \end{matrix}
  ```

### `multline`

Single numbered equation split across multiple lines: first line is left-aligned, intermediate lines are centered, and the last line is right-aligned.

- **Literal:** `\begin{multline} a + b + c \\ + d + e = f \end{multline}`
- **Inline:** $\begin{multline} a + b + c \\ + d + e = f \end{multline}$
- **Block:**

  ```math
  \begin{multline} a + b + c \\ + d + e = f \end{multline}
  ```

### `multline*`

Like multline, but with equation numbering suppressed.

- **Literal:** `\begin{multline*} a + b + c \\ + d + e = f \end{multline*}`
- **Inline:** $\begin{multline*} a + b + c \\ + d + e = f \end{multline*}$
- **Block:**

  ```math
  \begin{multline*} a + b + c \\ + d + e = f \end{multline*}
  ```

### `pmatrix`

Matrix environment with parenthesis delimiters ( ).

- **Literal:** `\begin{pmatrix} a & b \\ c & d \end{pmatrix}`
- **Inline:** $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$
- **Block:**

  ```math
  \begin{pmatrix} a & b \\ c & d \end{pmatrix}
  ```

### `smallmatrix`

Compact matrix for inline use. Uses reduced spacing and no surrounding delimiters (user must supply them manually).

- **Literal:** `\big(\begin{smallmatrix} a & b \\ c & d \end{smallmatrix}\big)`
- **Inline:** $\big(\begin{smallmatrix} a & b \\ c & d \end{smallmatrix}\big)$
- **Block:**

  ```math
  \big(\begin{smallmatrix} a & b \\ c & d \end{smallmatrix}\big)
  ```

### `split`

Sub-environment for splitting a single equation across multiple lines with alignment, used inside equation or other display environments.

- **Literal:** `\begin{equation} \begin{split} a &= b + c \\ &= d \end{split} \end{equation}`
- **Inline:** $\begin{equation} \begin{split} a &= b + c \\ &= d \end{split} \end{equation}$
- **Block:**

  ```math
  \begin{equation} \begin{split} a &= b + c \\ &= d \end{split} \end{equation}
  ```

### `subarray`

Provides multi-line sub- or superscripts for large operators, with a column alignment argument ('l', 'c', or 'r').

- **Literal:** `\sum_{\begin{subarray}{l} i \in \Lambda \\ 0 < j < n \end{subarray}} a_{ij}`
- **Inline:** $\sum_{\begin{subarray}{l} i \in \Lambda \\ 0 < j < n \end{subarray}} a_{ij}$
- **Block:**

  ```math
  \sum_{\begin{subarray}{l} i \in \Lambda \\ 0 < j < n \end{subarray}} a_{ij}
  ```

### `vmatrix`

Matrix environment with single vertical bar delimiters | |, typically used for determinants.

- **Literal:** `\begin{vmatrix} a & b \\ c & d \end{vmatrix}`
- **Inline:** $\begin{vmatrix} a & b \\ c & d \end{vmatrix}$
- **Block:**

  ```math
  \begin{vmatrix} a & b \\ c & d \end{vmatrix}
  ```

### `xalignat`

Extended alignment environment similar to alignat, with additional inter-column space. Requires column count argument. Largely superseded by alignat.

- **Literal:** `\begin{xalignat}{2} x &= 1 & y &= 2 \end{xalignat}`
- **Inline:** $\begin{xalignat}{2} x &= 1 & y &= 2 \end{xalignat}$
- **Block:**

  ```math
  \begin{xalignat}{2} x &= 1 & y &= 2 \end{xalignat}
  ```

### `xalignat*`

Like xalignat, but with equation numbering suppressed. Largely superseded by alignat*.

- **Literal:** `\begin{xalignat*}{2} x &= 1 & y &= 2 \end{xalignat*}`
- **Inline:** $\begin{xalignat*}{2} x &= 1 & y &= 2 \end{xalignat*}$
- **Block:**

  ```math
  \begin{xalignat*}{2} x &= 1 & y &= 2 \end{xalignat*}
  ```

### `xxalignat`

Double-extended alignment environment with no equation numbering. Largely superseded by alignat*.

- **Literal:** `\begin{xxalignat}{2} x &= 1 & y &= 2 \end{xxalignat}`
- **Inline:** $\begin{xxalignat}{2} x &= 1 & y &= 2 \end{xxalignat}$
- **Block:**

  ```math
  \begin{xxalignat}{2} x &= 1 & y &= 2 \end{xxalignat}
  ```

