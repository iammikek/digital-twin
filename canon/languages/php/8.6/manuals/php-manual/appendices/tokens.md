<!-- Source: PHP Documentation, php/doc-en, appendices/tokens.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# List of Parser Tokens

Various parts of the PHP language are represented internally by tokens. A code snippet that contains an invalid sequence of tokens may lead to errors like `Parse error: syntax error, unexpected token "==", expecting "(" in script.php on line 10."` where token `==` is internally represented by `T_IS_EQUAL`.

The following table lists all tokens. They are also available as PHP constants.

> [!NOTE]
> T\_\* constants values are automatically generated based on PHP's underlying parser infrastructure. This means that the concrete value of a token may change between two PHP versions. This means that your code should never rely directly on the original T\_\* values taken from PHP version X.Y.Z, to provide some compatibility across multiple PHP versions.
>
> To make use of T\_\* constants across multiple PHP versions, undefined constants may be defined by the user (using big numbers like `10000`) with an appropriate strategy that will work with both PHP versions and T\_\* values.
>
> ```
> <?php
> // Prior to PHP 7.4.0, T_FN is not defined.
> defined('T_FN') || define('T_FN', 10001);
> ?>
>
>    
> ```

| Token | Syntax | Reference |
|----|----|----|
| `T_ABSTRACT` (`int`) | abstract | [???](#language.oop5.abstract) |
| `T_AMPERSAND_FOLLOWED_BY_VAR_OR_VARARG` (`int`) | & | [???](#language.types.declarations) (available as of PHP 8.1.0) |
| `T_AMPERSAND_NOT_FOLLOWED_BY_VAR_OR_VARARG` (`int`) | & | [???](#language.types.declarations) (available as of PHP 8.1.0) |
| `T_AND_EQUAL` (`int`) | &= | [assignment operators](#language.operators.assignment) |
| `T_ARRAY` (`int`) | array() | `array`, [array syntax](#language.types.array.syntax) |
| `T_ARRAY_CAST` (`int`) | (array) | [type-casting](#language.types.typecasting) |
| `T_AS` (`int`) | as | [`foreach`](#control-structures.foreach) |
| `T_ATTRIBUTE` (`int`) | \#\[ | [attributes](#language.attributes) (available as of PHP 8.0.0) |
| `T_BAD_CHARACTER` (`int`) |  | anything below ASCII 32 except \t (0x09), \n (0x0a) and \r (0x0d) (available as of PHP 7.4.0) |
| `T_BOOLEAN_AND` (`int`) | && | [logical operators](#language.operators.logical) |
| `T_BOOLEAN_OR` (`int`) | \|\| | [logical operators](#language.operators.logical) |
| `T_BOOL_CAST` (`int`) | (bool) or (boolean) | [type-casting](#language.types.typecasting) |
| `T_BREAK` (`int`) | break | [break](#control-structures.break) |
| `T_CALLABLE` (`int`) | callable | [callable](#language.types.callable) |
| `T_CASE` (`int`) | case | [switch](#control-structures.switch) |
| `T_CATCH` (`int`) | catch | [???](#control-structures.catch) |
| `T_CLASS` (`int`) | class | [classes and objects](#language.oop5) |
| `T_CLASS_C` (`int`) | \_\_CLASS\_\_ | [magic constants](#language.constants.magic) |
| `T_CLONE` (`int`) | clone | [classes and objects](#language.oop5) |
| `T_CLOSE_TAG` (`int`) | ?\> or %\> | [escaping from HTML](#language.basic-syntax.phpmode) |
| `T_COALESCE` (`int`) | ?? | [comparison operators](#language.operators.comparison.coalesce) |
| `T_COALESCE_EQUAL` (`int`) | ??= | [assignment operators](#language.operators.assignment) (available as of PHP 7.4.0) |
| `T_COMMENT` (`int`) | // or \#, and /\* \*/ | [comments](#language.basic-syntax.comments) |
| `T_CONCAT_EQUAL` (`int`) | .= | [assignment operators](#language.operators.assignment) |
| `T_CONST` (`int`) | const | [class constants](#language.constants) |
| `T_CONSTANT_ENCAPSED_STRING` (`int`) | "foo" or 'bar' | [string syntax](#language.types.string.syntax) |
| `T_CONTINUE` (`int`) | continue | [continue](#control-structures.continue) |
| `T_CURLY_OPEN` (`int`) | {\$ | [advanced](#language.types.string.parsing.advanced) variable string interpolation |
| `T_DEC` (`int`) | -- | [incrementing/decrementing operators](#language.operators.increment) |
| `T_DECLARE` (`int`) | declare | [declare](#control-structures.declare) |
| `T_DEFAULT` (`int`) | default | [switch](#control-structures.switch) |
| `T_DIR` (`int`) | \_\_DIR\_\_ | [magic constants](#language.constants.magic) |
| `T_DIV_EQUAL` (`int`) | /= | [assignment operators](#language.operators.assignment) |
| `T_DNUMBER` (`int`) | 0.12, etc. | [floating point numbers](#language.types.float) |
| `T_DO` (`int`) | do | [do..while](#control-structures.do.while) |
| `T_DOC_COMMENT` (`int`) | /\*\* \*/ | [PHPDoc style comments](#language.basic-syntax.comments) |
| `T_DOLLAR_OPEN_CURLY_BRACES` (`int`) | \${ | [basic](#language.types.string.parsing.basic) variable string interpolation |
| `T_DOUBLE_ARROW` (`int`) | =\> | [array syntax](#language.types.array.syntax) |
| `T_DOUBLE_CAST` (`int`) | (real), (double) or (float) | [type-casting](#language.types.typecasting) |
| `T_DOUBLE_COLON` (`int`) | :: | see `T_PAAMAYIM_NEKUDOTAYIM` below |
| `T_ECHO` (`int`) | echo | `echo` |
| `T_ELLIPSIS` (`int`) | ... | [function arguments](#functions.variable-arg-list) |
| `T_ELSE` (`int`) | else | [else](#control-structures.else) |
| `T_ELSEIF` (`int`) | elseif | [elseif](#control-structures.elseif) |
| `T_EMPTY` (`int`) | empty | `empty` |
| `T_ENCAPSED_AND_WHITESPACE` (`int`) | " \$a" | [constant part of string with variables](#language.types.string.parsing) |
| `T_ENDDECLARE` (`int`) | enddeclare | [declare](#control-structures.declare), [alternative syntax](#control-structures.alternative-syntax) |
| `T_ENDFOR` (`int`) | endfor | [for](#control-structures.for), [alternative syntax](#control-structures.alternative-syntax) |
| `T_ENDFOREACH` (`int`) | endforeach | [`foreach`](#control-structures.foreach), [alternative syntax](#control-structures.alternative-syntax) |
| `T_ENDIF` (`int`) | endif | [if](#control-structures.if), [alternative syntax](#control-structures.alternative-syntax) |
| `T_ENDSWITCH` (`int`) | endswitch | [switch](#control-structures.switch), [alternative syntax](#control-structures.alternative-syntax) |
| `T_ENDWHILE` (`int`) | endwhile | [while](#control-structures.while), [alternative syntax](#control-structures.alternative-syntax) |
| `T_ENUM` (`int`) | enum | [Enumerations](#language.types.enumerations) (available as of PHP 8.1.0) |
| `T_END_HEREDOC` (`int`) |  | [heredoc syntax](#language.types.string.syntax.heredoc) |
| `T_EVAL` (`int`) | eval() | `eval` |
| `T_EXIT` (`int`) | exit or die | `exit`, `die` |
| `T_EXTENDS` (`int`) | extends | [extends](#language.oop5.basic.extends), [classes and objects](#language.oop5) |
| `T_FILE` (`int`) | \_\_FILE\_\_ | [magic constants](#language.constants.magic) |
| `T_FINAL` (`int`) | final | [???](#language.oop5.final) |
| `T_FINALLY` (`int`) | finally | [???](#control-structures.finally) |
| `T_FN` (`int`) | fn | [arrow functions](#functions.arrow) (available as of PHP 7.4.0) |
| `T_FOR` (`int`) | for | [for](#control-structures.for) |
| `T_FOREACH` (`int`) | foreach | [`foreach`](#control-structures.foreach) |
| `T_FUNCTION` (`int`) | function | [functions](#language.functions) |
| `T_FUNC_C` (`int`) | \_\_FUNCTION\_\_ | [magic constants](#language.constants.magic) |
| `T_GLOBAL` (`int`) | global | [variable scope](#language.variables.scope) |
| `T_GOTO` (`int`) | goto | [goto](#control-structures.goto) |
| `T_HALT_COMPILER` (`int`) | \_\_halt_compiler() | [???](#function.halt-compiler) |
| `T_IF` (`int`) | if | [if](#control-structures.if) |
| `T_IMPLEMENTS` (`int`) | implements | [???](#language.oop5.interfaces) |
| `T_INC` (`int`) | ++ | [incrementing/decrementing operators](#language.operators.increment) |
| `T_INCLUDE` (`int`) | include | `include` |
| `T_INCLUDE_ONCE` (`int`) | include_once | `include_once` |
| `T_INLINE_HTML` (`int`) |  | [text outside PHP](#language.basic-syntax.phpmode) |
| `T_INSTANCEOF` (`int`) | instanceof | [type operators](#language.operators.type) |
| `T_INSTEADOF` (`int`) | insteadof | [???](#language.oop5.traits) |
| `T_INTERFACE` (`int`) | interface | [???](#language.oop5.interfaces) |
| `T_INT_CAST` (`int`) | (int) or (integer) | [type-casting](#language.types.typecasting) |
| `T_ISSET` (`int`) | isset() | `isset` |
| `T_IS_EQUAL` (`int`) | == | [comparison operators](#language.operators.comparison) |
| `T_IS_GREATER_OR_EQUAL` (`int`) | \>= | [comparison operators](#language.operators.comparison) |
| `T_IS_IDENTICAL` (`int`) | === | [comparison operators](#language.operators.comparison) |
| `T_IS_NOT_EQUAL` (`int`) | != or \<\> | [comparison operators](#language.operators.comparison) |
| `T_IS_NOT_IDENTICAL` (`int`) | !== | [comparison operators](#language.operators.comparison) |
| `T_IS_SMALLER_OR_EQUAL` (`int`) | \<= | [comparison operators](#language.operators.comparison) |
| `T_LINE` (`int`) | \_\_LINE\_\_ | [magic constants](#language.constants.magic) |
| `T_LIST` (`int`) | list() | `list` |
| `T_LNUMBER` (`int`) | 123, 012, 0x1ac, etc. | [integers](#language.types.integer) |
| `T_LOGICAL_AND` (`int`) | and | [logical operators](#language.operators.logical) |
| `T_LOGICAL_OR` (`int`) | or | [logical operators](#language.operators.logical) |
| `T_LOGICAL_XOR` (`int`) | xor | [logical operators](#language.operators.logical) |
| `T_MATCH` (`int`) | match | (available as of PHP 8.0.0) |
| `T_METHOD_C` (`int`) | \_\_METHOD\_\_ | [magic constants](#language.constants.magic) |
| `T_MINUS_EQUAL` (`int`) | -= | [assignment operators](#language.operators.assignment) |
| `T_MOD_EQUAL` (`int`) | %= | [assignment operators](#language.operators.assignment) |
| `T_MUL_EQUAL` (`int`) | \*= | [assignment operators](#language.operators.assignment) |
| `T_NAMESPACE` (`int`) | namespace | [namespaces](#language.namespaces) |
| `T_NAME_FULLY_QUALIFIED` (`int`) | \App\Namespace | [namespaces](#language.namespaces) (available as of PHP 8.0.0) |
| `T_NAME_QUALIFIED` (`int`) | App\Namespace | [namespaces](#language.namespaces) (available as of PHP 8.0.0) |
| `T_NAME_RELATIVE` (`int`) | namespace\Namespace | [namespaces](#language.namespaces) (available as of PHP 8.0.0) |
| `T_NEW` (`int`) | new | [classes and objects](#language.oop5) |
| `T_NS_C` (`int`) | \_\_NAMESPACE\_\_ | [namespaces](#language.namespaces) |
| `T_NS_SEPARATOR` (`int`) | \\ | [namespaces](#language.namespaces) |
| `T_NUM_STRING` (`int`) | "\$a\[0\]" | [numeric array index inside string](#language.types.string.parsing) |
| `T_OBJECT_CAST` (`int`) | (object) | [type-casting](#language.types.typecasting) |
| `T_OBJECT_OPERATOR` (`int`) | -\> | [classes and objects](#language.oop5) |
| `T_NULLSAFE_OBJECT_OPERATOR` (`int`) | ?-\> | [classes and objects](#language.oop5) |
| `T_OPEN_TAG` (`int`) | \<?php, \<? or \<% | [escaping from HTML](#language.basic-syntax.phpmode) |
| `T_OPEN_TAG_WITH_ECHO` (`int`) | \<?= or \<%= | [escaping from HTML](#language.basic-syntax.phpmode) |
| `T_OR_EQUAL` (`int`) | \|= | [assignment operators](#language.operators.assignment) |
| `T_PAAMAYIM_NEKUDOTAYIM` (`int`) | :: | [scope resolution](#language.oop5.paamayim-nekudotayim). Also defined as `T_DOUBLE_COLON`. |
| `T_PIPE` | \|\> | [functional operators](#language.operators.functional) (available as of PHP 8.5.0) |
| `T_PLUS_EQUAL` (`int`) | += | [assignment operators](#language.operators.assignment) |
| `T_POW` (`int`) | \*\* | [arithmetic operators](#language.operators.arithmetic) |
| `T_POW_EQUAL` (`int`) | \*\*= | [assignment operators](#language.operators.assignment) |
| `T_PRINT` (`int`) | print | `print` |
| `T_PRIVATE` (`int`) | private | [classes and objects](#language.oop5) |
| `T_PRIVATE_SET` (`int`) | private(set) | property hooks (available as of PHP 8.4.0) |
| `T_PROPERTY_C` (`int`) | \_\_PROPERTY\_\_ | [magic constants](#language.constants.magic) (available as of PHP 8.4.0) |
| `T_PROTECTED` (`int`) | protected | [classes and objects](#language.oop5) |
| `T_PROTECTED_SET` (`int`) | protected(set) | property hooks (available as of PHP 8.4.0) |
| `T_PUBLIC` (`int`) | public | [classes and objects](#language.oop5) |
| `T_PUBLIC_SET` (`int`) | public(set) | property hooks (available as of PHP 8.4.0) |
| `T_READONLY` (`int`) | readonly | [classes and objects](#language.oop5) (available as of PHP 8.1.0) |
| `T_REQUIRE` (`int`) | require | `require` |
| `T_REQUIRE_ONCE` (`int`) | require_once | `require_once` |
| `T_RETURN` (`int`) | return | [returning values](#functions.returning-values) |
| `T_SL` (`int`) | \<\< | [bitwise operators](#language.operators.bitwise) |
| `T_SL_EQUAL` (`int`) | \<\<= | [assignment operators](#language.operators.assignment) |
| `T_SPACESHIP` (`int`) | \<=\> | [comparison operators](#language.operators.comparison) |
| `T_SR` (`int`) | \>\> | [bitwise operators](#language.operators.bitwise) |
| `T_SR_EQUAL` (`int`) | \>\>= | [assignment operators](#language.operators.assignment) |
| `T_START_HEREDOC` (`int`) | \<\<\< | [heredoc syntax](#language.types.string.syntax.heredoc) |
| `T_STATIC` (`int`) | static | [variable scope](#language.variables.scope) |
| `T_STRING` (`int`) | parent, self, etc. | identifiers, e.g. keywords like `parent` and `self`, function names, class names and more are matched. See also `T_CONSTANT_ENCAPSED_STRING`. |
| `T_STRING_CAST` (`int`) | (string) | [type-casting](#language.types.typecasting) |
| `T_STRING_VARNAME` (`int`) | "\${a | [variable variables](#language.variables.variable) to interpolate in a string |
| `T_SWITCH` (`int`) | switch | [switch](#control-structures.switch) |
| `T_THROW` (`int`) | throw | [???](#control-structures.throw) |
| `T_TRAIT` (`int`) | trait | [???](#language.oop5.traits) |
| `T_TRAIT_C` (`int`) | \_\_TRAIT\_\_ | `__TRAIT__` |
| `T_TRY` (`int`) | try | [???](#control-structures.try) |
| `T_UNSET` (`int`) | unset() | `unset` |
| `T_UNSET_CAST` (`int`) | (unset) | [type-casting](#language.types.typecasting) |
| `T_USE` (`int`) | use | [namespaces](#language.namespaces) |
| `T_VAR` (`int`) | var | [classes and objects](#language.oop5) |
| `T_VARIABLE` (`int`) | \$foo | [variables](#language.variables) |
| `T_VOID_CAST` | (void) | [void cast](#language.types.void) (available as of PHP 8.5.0) |
| `T_WHILE` (`int`) | while | [while](#control-structures.while), [do..while](#control-structures.do.while) |
| `T_WHITESPACE` (`int`) | \t \r\n |  |
| `T_XOR_EQUAL` (`int`) | ^= | [assignment operators](#language.operators.assignment) |
| `T_YIELD` (`int`) | yield | [generators](#control-structures.yield) |
| `T_YIELD_FROM` (`int`) | yield from | [generators](#control-structures.yield.from) |

Tokens

See also `token_name`.
