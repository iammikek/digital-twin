<!-- Source: PHP Documentation, php/doc-en, language/operators/precedence.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Operator Precedence

The precedence of an operator specifies how "tightly" it binds two expressions together. For example, in the expression `1 + 5 * 3`, the answer is `16` and not `18` because the multiplication ("\*") operator has a higher precedence than the addition ("+") operator. Parentheses may be used to force precedence, if necessary. For instance: `(1 + 5) * 3` evaluates to `18`.

When operators have equal precedence their associativity decides how the operators are grouped. For example "-" is left-associative, so `1 - 2 - 3` is grouped as `(1 - 2) - 3` and evaluates to `-4`. "=" on the other hand is right-associative, so `$a = $b = $c` is grouped as `$a = ($b = $c)`.

Operators of equal precedence that are non-associative cannot be used next to each other, for example `1 < 2 > 1` is illegal in PHP. The expression `1 <= 1 == 1` on the other hand is legal, because the `==` operator has a lower precedence than the `<=` operator.

Associativity is only meaningful for binary (and ternary) operators. Unary operators are either prefix or postfix so this notion is not applicable. For example `!!$a` can only be grouped as `!(!$a)`.

Use of parentheses, even when not strictly necessary, can often increase readability of the code by making grouping explicit rather than relying on the implicit operator precedence and associativity.

The following table lists the operators in order of precedence, with the highest-precedence ones at the top. Operators on the same line have equal precedence, in which case associativity decides grouping.

| Associativity | Operators | Additional Information |
|----|----|----|
| (n/a) | `clone` `new` | [clone](#language.oop5.cloning) and [new](#language.oop5.basic.new) |
| right | `**` | [arithmetic](#language.operators.arithmetic) |
| (n/a) | `+` `-` `++` `--` `~` `(int)` `(float)` `(string)` `(array)` `(object)` `(bool)` `@` | [arithmetic](#language.operators.arithmetic) (unary `+` and `-`), [increment/decrement](#language.operators.increment), [bitwise](#language.operators.bitwise), [type casting](#language.types.typecasting) [error control](#language.operators.errorcontrol) |
| left | `instanceof` | [type](#language.operators.type) |
| (n/a) | `!` | [logical](#language.operators.logical) |
| left | `*` `/` `%` | [arithmetic](#language.operators.arithmetic) |
| left | `+` `-` `.` | [arithmetic](#language.operators.arithmetic) (binary `+` and `-`), [array](#language.operators.array) [string](#language.operators.string) (`.` prior to PHP 8.0.0) |
| left | `<<` `>>` | [bitwise](#language.operators.bitwise) |
| left | `.` | [string](#language.operators.string) (as of PHP 8.0.0) |
| left | `|>` | [pipe](#language.operators.functional) |
| non-associative | `<` `<=` `>` `>=` | [comparison](#language.operators.comparison) |
| non-associative | `==` `!=` `===` `!==` `<>` `<=>` | [comparison](#language.operators.comparison) |
| left | `&` | [bitwise](#language.operators.bitwise) [references](#language.references) |
| left | `^` | [bitwise](#language.operators.bitwise) |
| left | `|` | [bitwise](#language.operators.bitwise) |
| left | `&&` | [logical](#language.operators.logical) |
| left | `||` | [logical](#language.operators.logical) |
| right | `??` | [null coalescing](#language.operators.comparison.coalesce) |
| non-associative | `? :` | [ternary](#language.operators.comparison.ternary) (left-associative prior to PHP 8.0.0) |
| right | `=` `+=` `-=` `*=` `**=` `/=` `.=` `%=` `&=` `|=` `^=` `<<=` `>>=` `??=` | [assignment](#language.operators.assignment) |
| (n/a) | `yield from` | [yield from](#control-structures.yield.from) |
| (n/a) | `=>` | [yield with keys](#language.generators.syntax) |
| (n/a) | `yield` | [yield](#control-structures.yield) |
| (n/a) | `print` | `print` |
| left | `and` | [logical](#language.operators.logical) |
| left | `xor` | [logical](#language.operators.logical) |
| left | `or` | [logical](#language.operators.logical) |
| (n/a) | `include` `include_once` `require` `require_once` | `include`, `include_once`, `require` `require_once` |
| (n/a) | `fn (...) =>` | [fn arrow](#functions.arrow) disambiguity |
| (n/a) | `throw` | [throw](#control-structures.throw) |

Operator Precedence

> [!NOTE]
> The unary operators sharing the row with the cast operators (`~`, `@`, and unary `+`/`-`) bind more tightly than `instanceof`, whereas `!` binds less tightly. Consequently `(int) $x instanceof Foo` is grouped as `((int) $x) instanceof Foo`, while `!$x instanceof Foo` is grouped as `!($x instanceof Foo)`.

<div class="example">

<div class="title">

Associativity

</div>

```
<?php
$a = 3 * 3 % 5; // (3 * 3) % 5 = 4
var_dump($a);

$a = 1;
$b = 2;
$a = $b += 3; // $a = ($b += 3) -> $a = 5, $b = 5
var_dump($a, $b);
?>

   
```

</div>

The ternary operator specifically requires the use of parenthesis to disambiguate precedence.

<div class="example">

<div class="title">

Explicit Precedence

</div>

```
<?php
$a = true ? 0 : (true ? 1 : 2);
var_dump($a);

// this is not allowed since PHP 8
// $a = true ? 0 : true ? 1 : 2;
?>

   
```

</div>

Operator precedence and associativity only determine how expressions are grouped, they do not specify an order of evaluation. PHP does not (in the general case) specify in which order an expression is evaluated and code that assumes a specific order of evaluation should be avoided, because the behavior can change between versions of PHP or depending on the surrounding code.

<div class="example">

<div class="title">

Undefined order of evaluation

</div>

```
<?php
$a = 1;
echo $a + $a++; // may print either 2 or 3

$i = 1;
$array[$i] = $i++; // may set either index 1 or 2
?>

   
```

</div>

<div class="example">

<div class="title">

`+`, `-` and `.` precedence

</div>

```
<?php
$x = 4;
// this line might result in unexpected output:
echo "x minus one equals " . $x-1 . ", or so I hope\n";

// the desired precedence can be enforced by using parentheses:
echo "x minus one equals " . ($x-1) . ", or so I hope\n";

// this is not allowed, and throws a TypeError:
echo (("x minus one equals " . $x) - 1) . ", or so I hope\n";
?>

   
```

    -1, or so I hope
    -1, or so I hope
    Fatal error: Uncaught TypeError: Unsupported operand types: string - int

       

</div>

<div class="example">

<div class="title">

Prior to PHP 8, `+`, `-` and `.` had the same precedence

</div>

```
<?php
$x = 4;
// this line might result in unexpected output:
echo "x minus one equals " . $x-1 . ", or so I hope\n";

// because it is evaluated like this line (prior to PHP 8.0.0):
echo (("x minus one equals " . $x) - 1) . ", or so I hope\n";

// the desired precedence can be enforced by using parentheses:
echo "x minus one equals " . ($x-1) . ", or so I hope\n";
?>

   
```

    -1, or so I hope
    -1, or so I hope
    x minus one equals 3, or so I hope

       

</div>

> [!NOTE]
> Although `=` has a lower precedence than most other operators, PHP will still allow expressions similar to the following: `if (!$a = foo())`, in which case the return value of `foo()` is put into `$a`.
>
> This is possible because the left-hand side of an assignment must be a variable, so the assignment is grouped with that variable rather than with the surrounding higher-precedence prefix operator. The same applies to the other prefix operators that take an expression operand, such as `clone`, the cast operators, `@` and `~`: for instance `clone $a = $b` is grouped as `clone ($a = $b)`, not `(clone $a) = $b`.

## Changelog

| Version | Description |
|----|----|
| 8.0.0 | String concatenation (`.`) now has a lower precedence than arithmetic addition/subtraction (`+` and `-`) and bitwise shift left/right (`<<` and `>>`); previously it had the same precedence as `+` and `-` and a higher precedence than `<<` and `>>`. |
| 8.0.0 | The ternary operator (`? :`) is non-associative now; previously it was left-associative. |
| 7.4.0 | Relying on the precedence of string concatenation (`.`) relative to arithmetic addition/subtraction (`+` or `-`) or bitwise shift left/right (`<<` or `>>`), i.e. using them together in an unparenthesized expression, is deprecated. |
| 7.4.0 | Relying on left-associativity of the ternary operator (`? :`), i.e. nesting multiple unparenthesized ternary operators, is deprecated. |
