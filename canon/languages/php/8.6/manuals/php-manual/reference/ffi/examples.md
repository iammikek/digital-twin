<!-- Source: PHP Documentation, php/doc-en, reference/ffi/examples.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Examples

## Basic FFI usage

Before diving into the details of the FFI API, lets take a look at a few examples demonstrating the simplicity of the FFI API usage for regular tasks.

> [!NOTE]
> Some of these examples require `libc.so.6` and as such will not work on systems where it is not available.

<div id="ffi.examples.function" class="example">

<div class="title">

Calling a function from shared library

</div>

```
<?php
// create FFI object, loading libc and exporting function printf()
$ffi = FFI::cdef(
    "int printf(const char *format, ...);", // this is a regular C declaration
    "libc.so.6");
// call C's printf()
$ffi->printf("Hello %s!\n", "world");
?>

   
```

    Hello world!

       

</div>

> [!NOTE]
> Note that some C functions need specific calling conventions, e.g. `__fastcall`, `__stdcall` or `,__vectorcall`.

<div id="ffi.examples.structure" class="example">

<div class="title">

Calling a function, returning a structure through an argument

</div>

```
<?php
// create gettimeofday() binding
$ffi = FFI::cdef("
    typedef unsigned int time_t;
    typedef unsigned int suseconds_t;

    struct timeval {
        time_t      tv_sec;
        suseconds_t tv_usec;
    };

    struct timezone {
        int tz_minuteswest;
        int tz_dsttime;
    };

    int gettimeofday(struct timeval *tv, struct timezone *tz);
", "libc.so.6");
// create C data structures
$tv = $ffi->new("struct timeval");
$tz = $ffi->new("struct timezone");
// call C's gettimeofday()
var_dump($ffi->gettimeofday(FFI::addr($tv), FFI::addr($tz)));
// access field of C data structure
var_dump($tv->tv_sec);
// print the whole C data structure
var_dump($tz);
?>

   
```

    int(0)
    int(1555946835)
    object(FFI\CData:struct timezone)#3 (2) {
      ["tz_minuteswest"]=>
      int(0)
      ["tz_dsttime"]=>
      int(0)
    }

       

</div>

<div id="ffi.examples.variable-existing" class="example">

<div class="title">

Accessing existing C variables

</div>

```
<?php
// create FFI object, loading libc and exporting errno variable
$ffi = FFI::cdef(
    "int errno;", // this is a regular C declaration
    "libc.so.6");
// print C's errno
var_dump($ffi->errno);
?>

   
```

    int(0)

       

</div>

<div id="ffi.examples.variable-creating" class="example">

<div class="title">

Creating and Modifying C variables

</div>

```
<?php
// create a new C int variable
$ffi = FFI::cdef();
$x = $ffi->new("int");
var_dump($x->cdata);

// simple assignment
$x->cdata = 5;
var_dump($x->cdata);

// compound assignment
$x->cdata += 2;
var_dump($x->cdata);
?>

   
```

    int(0)
    int(5)
    int(7)

       

</div>

<div id="ffi.examples.array" class="example">

<div class="title">

Working with C arrays

</div>

```
<?php
// create C data structure
$ffi = FFI::cdef();
$a = $ffi->new("long[1024]");
// work with it like with a regular PHP array
for ($i = 0; $i < count($a); $i++) {
    $a[$i] = $i;
}
var_dump($a[25]);
$sum = 0;
foreach ($a as $n) {
    $sum += $n;
}
var_dump($sum);
var_dump(count($a));
var_dump(FFI::sizeof($a));
?>

    
```

    int(25)
    int(523776)
    int(1024)
    int(8192)

        

</div>

<div id="ffi.examples.enum" class="example">

<div class="title">

Working with C enums

</div>

```
<?php
$a = FFI::cdef('typedef enum _zend_ffi_symbol_kind {
    ZEND_FFI_SYM_TYPE,
    ZEND_FFI_SYM_CONST = 2,
    ZEND_FFI_SYM_VAR,
    ZEND_FFI_SYM_FUNC
} zend_ffi_symbol_kind;
');
var_dump($a->ZEND_FFI_SYM_TYPE);
var_dump($a->ZEND_FFI_SYM_CONST);
var_dump($a->ZEND_FFI_SYM_VAR);
?>

    
```

    int(0)
    int(2)
    int(3)

       

</div>

## PHP Callbacks

It is possible to assign a PHP closure to a native variable of function pointer type or to pass it as a function argument:

<div class="example">

<div class="title">

Assigning a PHP `Closure` to a C function pointer

</div>

```
<?php
$zend = FFI::cdef("
    typedef int (*zend_write_func_t)(const char *str, size_t str_length);
    extern zend_write_func_t zend_write;
");

echo "Hello World 1!\n";

$orig_zend_write = clone $zend->zend_write;
$zend->zend_write = function($str, $len) {
    global $orig_zend_write;
    $orig_zend_write("{\n\t", 3);
    $ret = $orig_zend_write($str, $len);
    $orig_zend_write("}\n", 2);
    return $ret;
};
echo "Hello World 2!\n";
$zend->zend_write = $orig_zend_write;
echo "Hello World 3!\n";
?>

    
```

    Hello World 1!
    {
            Hello World 2!
    }
    Hello World 3!

        

</div>

Although this works, this functionality is not supported on all libffi platforms, is not efficient and leaks resources by the end of request.

> [!TIP]
> It is therefore recommended to minimize the usage of PHP callbacks.

## A Complete PHP/FFI/preloading Example

<div class="informalexample">

`php.ini`

```
ffi.enable=preload
opcache.preload=preload.php

   
```

`preload.php`

```
<?php
FFI::load(__DIR__ . "/dummy.h");
opcache_compile_file(__DIR__ . "/dummy.php");
?>

   
```

`dummy.h`

```
#define FFI_SCOPE "DUMMY"
#define FFI_LIB "libc.so.6"

int printf(const char *format, ...);

   
```

`dummy.php`

```
<?php
final class Dummy {
    private static $ffi = null;
    function __construct() {
        if (is_null(self::$ffi)) {
            self::$ffi = FFI::scope("DUMMY");
        }
    }
    function printf($format, ...$args) {
       return (int) self::$ffi->printf($format, ...$args);
    }
}
?>

   
```

`test.php`

```
<?php
$d = new Dummy();
$d->printf("Hello %s!\n", "world");
?>

   
```

</div>
