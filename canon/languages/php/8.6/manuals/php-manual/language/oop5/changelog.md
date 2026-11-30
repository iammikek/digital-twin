<!-- Source: PHP Documentation, php/doc-en, language/oop5/changelog.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# OOP Changelog

Changes to the PHP OOP model are logged here. Descriptions and other notes regarding these features are documented within the OOP model documentation.

| Version | Description |
|----|----|
| 8.5.0 | Changed: A method that returns `static` may now be overridden in a final class to declare `self` or the class's own type as its return type, as these are equivalent to `static` in a class that cannot be extended further. |
| 8.5.0 | Changed: [Traits](#language.oop5.traits) are now bound to a class before its parent class. |
| 8.4.0 | Added: Support for [Property Hooks](#language.oop5.property-hooks). |
| 8.4.0 | Added: Support for [Lazy Objects](#language.oop5.lazy-objects). |
| 8.1.0 | Added: Support for the final modifier for class constants. Also, interface constants become overridable by default. |
| 8.0.0 | Added: Support for the [nullsafe operator](#language.oop5.basic.nullsafe) *?-\>* to access properties and methods on objects that may be null. |
| 7.4.0 | Changed: It is now possible to throw an exception within `__toString`. |
| 7.4.0 | Added: Support for limited return type covariance and argument type contravariance. Full variance support is only available if autoloading is used. Inside a single file only non-cyclic type references are possible. |
| 7.4.0 | Added: It is now possible to type class properties. |
| 7.3.0 | Incompatibility: Argument unpacking of `Traversable`s with non-`int` keys is no longer supported. This behaviour was not intended and thus has been removed. |
| 7.3.0 | Incompatibility: In previous versions it was possible to separate the static properties by assigning a reference. This has been removed. |
| 7.3.0 | Changed: The [instanceof](#language.operators.type) operator now allows literals as the first operand, in which case the result is always `false`. |
| 7.2.0 | Deprecated: The `__autoload` method has been deprecated in favour of `spl_autoload_register`. |
| 7.2.0 | Changed: The following name cannot be used to name classes, interfaces, or traits: `object`. |
| 7.2.0 | Changed: A trailing comma can now be added to the group-use syntax for namespaces. |
| 7.2.0 | Changed: Parameter type widening. Parameter types from overridden methods and from interface implementations may now be omitted. |
| 7.2.0 | Changed: Abstract methods can now be overridden when an abstract class extends another abstract class. |
| 7.1.0 | Changed: The following names cannot be used to name classes, interfaces, or traits: `void` and `iterable`. |
| 7.1.0 | Added: It is now possible to specify the [visibility of class constants](#language.oop5.visiblity-constants). |
| 7.0.0 | Deprecated: [Static](#language.oop5.static) calls to methods that are not declared static. |
| 7.0.0 | Deprecated: PHP 4 style [ constructor](#language.oop5.decon). I.e. methods that have the same name as the class they are defined in. |
| 7.0.0 | Added: Group *use* declaration: classes, functions and constants being imported from the same namespace can now be grouped together in a single use statement. |
| 7.0.0 | Added: Support for [anonymous classes](#language.oop5.anonymous) has been added via `new class`. |
| 7.0.0 | Incompatibility: Iterating over a non-`Traversable` `object` will now have the same behaviour as iterating over by-reference `array`s. |
| 7.0.0 | Changed: Defining (compatible) properties in two used [traits](#language.oop5.traits) no longer triggers an error. |
| 5.6.0 | Added: The [\_\_debugInfo()](#object.debuginfo) method. |
| 5.5.0 | Added: The [::class](#language.oop5.basic.class.class) magic constant. |
| 5.5.0 | Added: [finally](#control-structures.finally) to handle exceptions. |
| 5.4.0 | Added: [traits](#language.oop5.traits). |
| 5.4.0 | Changed: If an [abstract](#language.oop5.abstract) class defines a signature for the [ constructor](#language.oop5.decon) it will now be enforced. |
| 5.3.3 | Changed: Methods with the same name as the last element of a [namespaced](#language.namespaces) class name will no longer be treated as [constructor](#language.oop5.decon). This change doesn't affect non-namespaced classes. |
| 5.3.0 | Changed: Classes that implement interfaces with methods that have default values in the prototype are no longer required to match the interface's default value. |
| 5.3.0 | Changed: It's now possible to reference the class using a variable (e.g., `echo $classname::constant;`). The variable's value can not be a keyword (e.g., `self`, `parent` or `static`). |
| 5.3.0 | Changed: An `E_WARNING` level error is issued if the magic [overloading](#language.oop5.overloading) methods are declared [static](#language.oop5.static). It also enforces the public visibility requirement. |
| 5.3.0 | Changed: Prior to 5.3.0, exceptions thrown in the `__autoload` function could not be caught in the [catch](#control-structures.catch) block, and would result in a fatal error. Exceptions now thrown in the \_\_autoload function can be caught in the [catch](#control-structures.catch) block, with one provision. If throwing a custom exception, then the custom exception class must be available. The \_\_autoload function may be used recursively to autoload the custom exception class. |
| 5.3.0 | Added: The [\_\_callStatic](#language.oop5.overloading) method. |
| 5.3.0 | Added: [heredoc](#language.types.string.syntax.heredoc) and [nowdoc](#language.types.string.syntax.nowdoc) support for class *const* and property definitions. Note: heredoc values must follow the same rules as double-quoted strings, (e.g. no variables within). |
| 5.3.0 | Added: [Late Static Bindings](#language.oop5.late-static-bindings). |
| 5.3.0 | Added: The [\_\_invoke()](#object.invoke) method. |
| 5.2.0 | Changed: The [\_\_toString()](#object.tostring) method was only called when it was directly combined with `echo` or `print`. But now, it is called in any `string` context (e.g. in `printf` with `%s` modifier) but not in other type contexts (e.g. with `%d` modifier). As of PHP 5.2.0, converting `object`s without a [\_\_toString](#object.tostring) method to `string` emits a `E_RECOVERABLE_ERROR` level error. |
| 5.1.3 | Changed: In previous versions of PHP 5, the use of `var` was considered deprecated and would issue an `E_STRICT` level error. It's no longer deprecated, therefore does not emit the error. |
| 5.1.0 | Changed: The [\_\_set_state()](#object.set-state) static method is now called for classes exported by `var_export`. |
| 5.1.0 | Added: The [\_\_isset()](#object.isset) and [\_\_unset()](#object.unset) methods. |
