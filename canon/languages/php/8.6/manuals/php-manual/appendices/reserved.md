<!-- Source: PHP Documentation, php/doc-en, appendices/reserved.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# List of Reserved Words

The following is a listing of predefined identifiers in PHP. None of the identifiers listed here should be used as identifiers in any of your scripts unless explicitly noted otherwise. These lists include keywords and predefined variables, constant, and class names. These lists are neither exhaustive nor complete.

# List of Keywords

These words have special meaning in PHP. Some of them represent things which look like functions, some look like constants, and so on - but they're not, really: they are language constructs. The following words cannot be used as constants, class names, or function names. They are, however, allowed as property, constant, and method names of classes, interfaces, traits and enums, except that `class` may not be used as constant name.

|  |  |  |  |  |
|----|----|----|----|----|
| `__halt_compiler` | [abstract](#language.oop5.abstract) | [and](#language.operators.logical) | `array` | [as](#control-structures.foreach) |
| [break](#control-structures.break) | [callable](#language.types.callable) | [case](#control-structures.switch) | [catch](#control-structures.catch) | [class](#language.oop5.basic.class) |
| [clone](#language.oop5.cloning) | [const](#language.oop5.constants) | [continue](#control-structures.continue) | [declare](#control-structures.declare) | [default](#control-structures.switch) |
| `die` | [do](#control-structures.do.while) | `echo` | [else](#control-structures.else) | [elseif](#control-structures.elseif) |
| `empty` | [enddeclare](#control-structures.declare) | [endfor](#control-structures.alternative-syntax) | [endforeach](#control-structures.alternative-syntax) | [endif](#control-structures.alternative-syntax) |
| [endswitch](#control-structures.alternative-syntax) | [endwhile](#control-structures.alternative-syntax) | `eval` | `exit` | [extends](#language.oop5.basic.extends) |
| [final](#language.oop5.final) | [finally](#control-structures.finally) | [fn](#functions.arrow) (as of PHP 7.4) | [for](#control-structures.for) | [foreach](#control-structures.foreach) |
| [function](#functions.user-defined) | [global](#language.variables.scope) | [goto](#control-structures.goto) | [if](#control-structures.if) | [implements](#language.oop5.interfaces) |
| `include` | `include_once` | [instanceof](#language.operators.type) | [insteadof](#language.oop5.traits.conflict) | [interface](#language.oop5.interfaces) |
| `isset` | `list` | (as of PHP 8.0) | [namespace](#language.namespaces) | [new](#language.oop5.basic.new) |
| [or](#language.operators.logical) | `print` | [private](#language.oop5.visibility) | [protected](#language.oop5.visibility) | [public](#language.oop5.visibility) |
| [readonly](#language.oop5.properties.readonly-properties) (as of PHP 8.1.0) \* | `require` | `require_once` | `return` | [static](#language.variables.scope) |
| [switch](#control-structures.switch) | [throw](#control-structures.throw) | [trait](#language.oop5.traits) | [try](#control-structures.try) | `unset` |
| [use](#language.namespaces.importing) | [var](#language.oop5.properties) | [while](#control-structures.while) | [xor](#language.operators.logical) | [yield](#language.generators) |
| [yield from](#control-structures.yield.from) |  |  |  |  |

PHP Keywords

\* `readonly` may be used as function name.

|  |  |  |  |  |
|----|----|----|----|----|
| [\_\_CLASS\_\_](#language.constants.magic) | [\_\_DIR\_\_](#language.constants.magic) | [\_\_FILE\_\_](#language.constants.magic) | [\_\_FUNCTION\_\_](#language.constants.magic) | [\_\_LINE\_\_](#language.constants.magic) |
| [\_\_METHOD\_\_](#language.constants.magic) | [\_\_PROPERTY\_\_](#language.constants.magic) | [\_\_NAMESPACE\_\_](#language.namespaces.nsconstants) | [\_\_TRAIT\_\_](#language.constants.magic) |  |

Compile-time constants

# Predefined Classes

This section lists standard predefined classes. Miscellaneous extensions define other classes which are described in their reference.

## Standard Defined Classes

These classes are defined in the standard set of functions included in the PHP build.

`Directory`  
Created by `dir`.

`stdClass`  
A generic empty class created as a result of [typecasting to object](#language.types.object.casting) or various standard functions.

`__PHP_Incomplete_Class`  
Possibly created by `unserialize`.

`Exception`  

`ErrorException`  

`php_user_filter`  

`Closure`  
The predefined final class `Closure` is used for representing [anonymous functions](#functions.anonymous).

`Generator`  
The predefined final class `Generator` is used for representing [generators](#language.generators).

`ArithmeticError`  

`AssertionError`  

`DivisionByZeroError`  

`Error`  

`Throwable`  

`ParseError`  

`TypeError`  

## Special classes

Following identifiers may not be used as a class name as they have special purpose.

`self`  
[Current class](#language.oop5.paamayim-nekudotayim).

`static`  
[Current class in runtime](#language.oop5.late-static-bindings).

`parent`  
[Parent class](#language.oop5.paamayim-nekudotayim).

# List of other reserved words

The following words cannot be used to name a class, interface, trait or enum. Prior to PHP 8.0, they are also prohibited from being used in namespaces.

|  |  |  |  |
|----|----|----|----|
| parent | self | int | float |
| bool | string | true | false |
| null | void (as of PHP 7.1) | iterable (as of PHP 7.1) | object (as of PHP 7.2) |
| mixed (as of PHP 8.0) | never (as of PHP 8.1) | array (as of PHP 8.5) | callable (as of PHP 8.5) |

Reserved words

The following list of words have had soft reservations placed on them. Whilst they may still be used as class, interface, trait and enum names, usage of them is highly discouraged since they may be used in future versions of PHP.

|      |          |         |     |
|------|----------|---------|-----|
| enum | resource | numeric |     |

Soft reserved words
