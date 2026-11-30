<!-- Source: PHP Documentation, php/doc-en, reference/errorfunc/functions/debug-backtrace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

debug_backtrace

Generates a backtrace

# Description

    array debug_backtrace([int $options = DEBUG_BACKTRACE_PROVIDE_OBJECT], [int $limit = 0])

`debug_backtrace` generates a PHP backtrace.

# Parameters

`options`  
This parameter is a bitmask for the following options:

|  |  |
|----|----|
| DEBUG_BACKTRACE_PROVIDE_OBJECT | Whether or not to populate the "object" index. |
| DEBUG_BACKTRACE_IGNORE_ARGS | Whether or not to omit the "args" index, and thus all the function/method arguments, to save memory. |

`debug_backtrace` options

> [!NOTE]
> There are four possible combinations:
>
> <table>
> <caption><code>debug_backtrace</code> options</caption>
> <tbody>
> <tr>
> <td><code>debug_backtrace()</code></td>
> <td rowspan="2">Populates both indexes</td>
> </tr>
> <tr>
> <td><code>debug_backtrace(DEBUG_BACKTRACE_PROVIDE_OBJECT)</code></td>
> </tr>
> <tr>
> <td><code>debug_backtrace(~DEBUG_BACKTRACE_PROVIDE_OBJECT)</code></td>
> <td rowspan="2">Omits index <code>"object"</code> and populates index <code>"args"</code>.</td>
> </tr>
> <tr>
> <td><code>debug_backtrace(0)</code></td>
> </tr>
> <tr>
> <td><code>debug_backtrace(DEBUG_BACKTRACE_IGNORE_ARGS)</code></td>
> <td rowspan="2">Omits <em>both</em> index <code>"object"</code> <em>and</em> index <code>"args"</code>.</td>
> </tr>
> <tr>
> <td><code>debug_backtrace(~DEBUG_BACKTRACE_PROVIDE_OBJECT | DEBUG_BACKTRACE_IGNORE_ARGS)</code></td>
> </tr>
> <tr>
> <td><code>debug_backtrace(DEBUG_BACKTRACE_PROVIDE_OBJECT|DEBUG_BACKTRACE_IGNORE_ARGS)</code></td>
> <td>Populate index <code>"object"</code> <em>and</em> omit index <code>"args"</code>.</td>
> </tr>
> </tbody>
> </table>

`limit`  
This parameter can be used to limit the number of stack frames returned. By default (`limit`=`0`) it returns all stack frames.

# Return Values

Returns an array of associative `array`s. The possible returned elements are as follows:

| Name | Type | Description |
|----|----|----|
| function | `string` | The current function name. See also [\_\_FUNCTION\_\_](#language.constants.magic). |
| line | `int` | The current line number. See also [\_\_LINE\_\_](#language.constants.magic). |
| file | `string` | The current file name. See also [\_\_FILE\_\_](#language.constants.magic). |
| class | `string` | The current [class](#language.oop5) name. See also [\_\_CLASS\_\_](#language.constants.magic) |
| object | `object` | The current [object](#language.oop5) if `DEBUG_BACKTRACE_PROVIDE_OBJECT` is given. |
| type | `string` | The current call type. If a method call, "-\>" is returned. If a static method call, "::" is returned. If a function call, nothing is returned. |
| args | `array` | If inside a function, this lists the functions arguments. If inside an included file, this lists the included file name(s). Unless `DEBUG_BACKTRACE_IGNORE_ARGS` is given. |

Possible returned elements from `debug_backtrace`

# Examples

<div class="example">

<div class="title">

`debug_backtrace` example

</div>

```
<?php
// filename: /tmp/a.php

function a_test($str)
{
    echo "\nHi: $str";
    var_dump(debug_backtrace());
}

a_test('friend');
?>

<?php
// filename: /tmp/b.php
include_once '/tmp/a.php';
?>

    
```

Results similar to the following when executing `/tmp/b.php`:

    Hi: friend
    array(2) {
    [0]=>
    array(4) {
        ["file"] => string(10) "/tmp/a.php"
        ["line"] => int(10)
        ["function"] => string(6) "a_test"
        ["args"]=>
        array(1) {
          [0] => &string(6) "friend"
        }
    }
    [1]=>
    array(4) {
        ["file"] => string(10) "/tmp/b.php"
        ["line"] => int(2)
        ["args"] =>
        array(1) {
          [0] => string(10) "/tmp/a.php"
        }
        ["function"] => string(12) "include_once"
      }
    }

        

</div>

# See Also

`trigger_error`, `debug_print_backtrace`
