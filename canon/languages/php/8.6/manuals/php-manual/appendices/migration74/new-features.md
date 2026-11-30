<!-- Source: PHP Documentation, php/doc-en, appendices/migration74/new-features.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# New Features

## PHP Core

### Typed properties

Class properties now support type declarations.

<div class="informalexample">

```
<?php
class User {
    public int $id;
    public string $name;
}
?>

     
```

</div>

The above example will enforce that `$user->id` can only be assigned `int` values and `$user->name` can only be assigned `string` values.

### Arrow functions

[Arrow functions](#functions.arrow) provide a shorthand syntax for defining functions with implicit by-value scope binding.

<div class="informalexample">

```
<?php
$factor = 10;
$nums = array_map(fn($n) => $n * $factor, [1, 2, 3, 4]);
// $nums = array(10, 20, 30, 40);
?>

     
```

</div>

### Limited return type covariance and argument type contravariance

The following code will now work:

<div class="informalexample">

```
<?php
class A {}
class B extends A {}

class Producer {
    public function method(): A {}
}
class ChildProducer extends Producer {
    public function method(): B {}
}
?>

     
```

</div>

Full variance support is only available if autoloading is used. Inside a single file only non-cyclic type references are possible, because all classes need to be available before they are referenced.

<div class="informalexample">

```
<?php

/**
 * These classes satisfy the LSP requirements, because C is a subtype of A.
 * However, at the time class B is declared, class C is not yet available
 */
class A
{
    public function method(): A {}
}

class B extends A
{
    // Fatal error: Could not check compatibility between B::method():C and
    // A::method(): A, because class C is not available
    public function method(): C {}
}

class C extends B {}

?>

     
```

</div>

### Null coalescing assignment operator

<div class="informalexample">

```
<?php
$array['key'] ??= computeDefault();
// is roughly equivalent to
if (!isset($array['key'])) {
    $array['key'] = computeDefault();
}
?>

     
```

</div>

### Unpacking inside arrays

<div class="informalexample">

```
<?php
$parts = ['apple', 'pear'];
$fruits = ['banana', 'orange', ...$parts, 'watermelon'];
// ['banana', 'orange', 'apple', 'pear', 'watermelon'];
?>

     
```

</div>

### Numeric literal separator

Numeric literals can contain underscores between digits.

<div class="informalexample">

```
<?php
6.674_083e-11; // float
299_792_458;   // decimal
0xCAFE_F00D;   // hexadecimal
0b0101_1111;   // binary
?>

     
```

</div>

### Weak references

[Weak references](#class.weakreference) allow the programmer to retain a reference to an object that does not prevent the object from being destroyed.

### Allow exceptions from \_\_toString()

Throwing exceptions from [\_\_toString()](#object.tostring) is now permitted. Previously this resulted in a fatal error. Existing recoverable fatal errors in string conversions have been converted to `Error` exceptions.

## CURL

`CURLFile` now supports stream wrappers in addition to plain file names, if the extension has been built against libcurl \>= 7.56.0.

## Filter

The `FILTER_VALIDATE_FLOAT` filter now supports the `min_range` and `max_range` options, with the same semantics as `FILTER_VALIDATE_INT`.

## FFI

FFI is a new extension, which provides a simple way to call native functions, access native variables, and create/access data structures defined in C libraries.

## GD

Added the `IMG_FILTER_SCATTER` image filter to apply a scatter filter to images.

## Hash

Added `crc32c` hash using Castagnoli's polynomial. This CRC32 variant is used by storage systems, such as iSCSI, SCTP, Btrfs and ext4.

## Multibyte String

Added the `mb_str_split` function, which provides the same functionality as `str_split`, but operating on code points rather than bytes.

## OPcache

[Support for preloading code](#opcache.preloading) has been added.

## Regular Expressions (Perl-Compatible)

The `preg_replace_callback` and `preg_replace_callback_array` functions now accept an additional `flags` argument, with support for the `PREG_OFFSET_CAPTURE` and `PREG_UNMATCHED_AS_NULL` flags. This influences the format of the matches array passed to the callback function.

## PDO

The username and password can now be specified as part of the PDO DSN for the mysql, mssql, sybase, dblib, firebird and oci drivers. Previously this was only supported by the pgsql driver. If a username/password is specified both in the constructor and the DSN, the constructor takes precedence.

It is now possible to escape question marks in SQL queries to avoid them being interpreted as parameter placeholders. Writing `??` allows sending a single question mark to the database and e.g. use the PostgreSQL JSON key exists (`?`) operator.

## PDO_OCI

PDOStatement::getColumnMeta is now available.

## PDO_SQLite

`PDOStatement::getAttribute(PDO::SQLITE_ATTR_READONLY_STATEMENT)` allows checking whether the statement is read-only, i.e. if it doesn't modify the database.

`PDO::setAttribute(PDO::SQLITE_ATTR_EXTENDED_RESULT_CODES, true)` enables the use of SQLite3 extended result codes in `PDO::errorInfo` and `PDOStatement::errorInfo`.

## SQLite3

Added SQLite3::lastExtendedErrorCode to fetch the last extended result code.

Added `SQLite3::enableExtendedResultCodes($enable = true)`, which will make SQLite3::lastErrorCode return extended result codes.

## Standard

### strip_tags() with array of tag names

`strip_tags` now also accepts an array of allowed tags: instead of `strip_tags($str, '<a><p>')` you can now write `strip_tags($str, ['a', 'p'])`.

### Custom object serialization

A new mechanism for custom object serialization has been added, which uses two new magic methods: `__serialize` and `__unserialize`.

<div class="informalexample">

```
<?php
// Returns array containing all the necessary state of the object.
public function __serialize(): array
{
}

// Restores the object state from the given data array.
public function __unserialize(array $data): void
{
}
?>

     
```

</div>

The new serialization mechanism supersedes the Serializable interface, which will be deprecated in the future.

### Array merge functions without arguments

`array_merge` and `array_merge_recursive` may now be called without any arguments, in which case they will return an empty array. This is useful in conjunction with the spread operator, e.g. `array_merge(...$arrays)`.

### `proc_open` function

`proc_open` now accepts an array instead of a string for the command. In this case the process will be opened directly (without going through a shell) and PHP will take care of any necessary argument escaping.

<div class="informalexample">

```
<?php
proc_open(['php', '-r', 'echo "Hello World\n";'], $descriptors, $pipes);
?>

     
```

</div>

`proc_open` now supports `redirect` and `null` descriptors.

<div class="informalexample">

```
<?php
// Like 2>&1 on the shell
proc_open($cmd, [1 => ['pipe', 'w'], 2 => ['redirect', 1]], $pipes);
// Like 2>/dev/null or 2>nul on the shell
proc_open($cmd, [1 => ['pipe', 'w'], 2 => ['null']], $pipes);
?>

     
```

</div>

### argon2i(d) without libargon

`password_hash` now has the argon2i and argon2id implementations from the sodium extension when PHP is built without libargon.
