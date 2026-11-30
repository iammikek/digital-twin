<!-- Source: PHP Documentation, php/doc-en, language/operators.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Operators

An operator is something that takes one or more values (or expressions, in programming jargon) and yields another value (so that the construction itself becomes an expression).

Operators can be grouped according to the number of values they take. Unary operators take only one value, for example `!` (the [logical not operator](#language.operators.logical)) or `++` (the [increment operator](#language.operators.increment)). Binary operators take two values, such as the familiar [arithmetical operators](#language.operators.arithmetic) `+` (plus) and `-` (minus), and the majority of PHP operators fall into this category. Finally, there is a single [ternary operator](#language.operators.comparison.ternary), `? :`, which takes three values; this is usually referred to simply as "the ternary operator" (although it could perhaps more properly be called the conditional operator).

A full list of PHP operators follows in the section [Operator Precedence](#language.operators.precedence). The section also explains operator precedence and associativity, which govern exactly how expressions containing several different operators are evaluated.

There is a PECL extension that allows for overloading of some operators for objects. For more information, see the [Operator Overloading for Objects](#book.operator) section.
