<!-- Source: PHP Documentation, php/doc-en, language/variables.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Variables

## Basics

Variables in PHP are represented by a dollar sign followed by the name of the variable. The variable name is case-sensitive.

A valid variable name starts with a letter (`A-Z`, `a-z`, or the bytes from 128 through 255) or underscore, followed by any number of letters, numbers, or underscores. As a regular expression, it would be expressed thus: `^[a-zA-Z_\x80-\xff][a-zA-Z0-9_\x80-\xff]*$`

> [!NOTE]
> Variable names are compared as bytes, not as characters. PHP does not interpret or validate the encoding of the bytes from 128 through 255, and two names refer to the same variable only when their bytes are identical.
>
> One consequence is that names written in UTF-8 work, because every byte of a UTF-8 multi-byte sequence falls inside the accepted range. The same holds for any encoding whose non-ASCII bytes all fall in that range, and for byte sequences that are not valid text in any encoding. Encodings that use bytes below 128 within a multi-byte sequence, such as Shift-JIS or UTF-16, do not.
>
> Another is that two names which display identically may be distinct. `ä` encoded as U+00E4 and as `a` followed by the combining diaeresis U+0308 are different variables, as are a name with and without a trailing U+00A0 NO-BREAK SPACE.

> [!NOTE]
> `$this` is a special variable that can't be assigned. Prior to PHP 7.1.0, indirect assignment (e.g. by using [variable variables](#language.variables.variable)) was possible.

<div class="example">

<div class="title">

Valid variable names

</div>

```
<?php
$var = 'Bob';
$Var = 'Joe';
echo "$var, $Var";      // outputs "Bob, Joe"

$_4site = 'not yet';    // valid; starts with an underscore
$täyte = 'mansikka';    // valid; 'ä' is (Extended) ASCII 228.

    
```

</div>

<div class="example">

<div class="title">

Invalid variable names

</div>

```
<?php
$4site = 'not yet';     // invalid; starts with a number

    
```

</div>

PHP accepts a sequence of any bytes as a variable name. Variable names that do not follow the above-mentioned naming rules can only be accessed dynamically at runtime. See [variable variables](#language.variables.variable) for information on how to access them.

<div class="example">

<div class="title">

Accessing obscure variable names

</div>

```
<?php
${'invalid-name'} = 'bar';
$name = 'invalid-name';
echo ${'invalid-name'}, " ", $$name;

    
```

    bar bar

        

</div>

By default, variables are always assigned by value. That is to say, when an expression is assigned to a variable, the entire value of the original expression is copied into the destination variable. This means, for instance, that after assigning one variable's value to another, changing one of those variables will have no effect on the other. For more information on this kind of assignment, see the chapter on [Expressions](#language.expressions).

PHP also offers another way to assign values to variables: [assign by reference](#language.references). This means that the new variable simply references (in other words, "becomes an alias for" or "points to") the original variable. Changes to the new variable affect the original, and vice versa.

To assign by reference, simply prepend an ampersand (&) to the beginning of the variable which is being assigned (the source variable). For instance, the following code snippet outputs '`My name is Bob`' twice:

<div class="informalexample">

```
<?php
$foo = 'Bob';              // Assign the value 'Bob' to $foo
$bar = &$foo;              // Reference $foo via $bar.
$bar = "My name is $bar";  // Alter $bar...
echo $bar . PHP_EOL;
echo $foo . PHP_EOL;       // $foo is altered too.

     
```

</div>

One important thing to note is that only variables may be assigned by reference.

<div class="informalexample">

```
<?php
$original = 25;
$ref1 = &$original;        // This is a valid assignment.
$ref2 = &(24 * 7);         // Invalid; references an unnamed expression.

     
```

</div>

<div class="informalexample">

```
<?php
// Note the lack of & indicating a returned reference in the function declaration.
// i.e. the function does not return a reference, so the result cannot be assigned by reference
function test()
{
   $original = 25;
   return $original;
}

// Note: A notice is issued, but the non-reference value is assigned
$result1 = &test();        // Invalid because test() doesn't return a variable by reference.
var_dump($result1);

// This function is defined as returning a reference, but does not return a variable
function &test2()
{
    return 26;             // Invalid because the returned value isn't a variable reference.
}

// Note: The non-reference value is assigned
$result2 = &test2();
var_dump($result2);

     
```

</div>

It is not necessary to declare variables in PHP, however, it is a very good practice. Accessing an undefined variable will result in an `E_WARNING` (prior to PHP 8.0.0, `E_NOTICE`). An undefined variable has a default value of `null`. The `isset` language construct can be used to detect if a variable has already been initialized.

<div class="example">

<div class="title">

Default value of an uninitialized variable

</div>

```
<?php
// Unset AND unreferenced (no use context) variable.
var_dump($unset_var);

     
```

    Warning: Undefined variable $unset_var in ...
    NULL

         

</div>

PHP allows array autovivification (automatic creation of new arrays) from an undefined variable. Appending an element to an undefined variable will create a new array and will not generate a warning.

<div class="example">

<div class="title">

Autovivification of an array from an undefined variable

</div>

```
<?php
$unset_array[] = 'value'; // Does not generate a warning.
var_dump($unset_array);

    
```

</div>

> [!WARNING]
> Relying on the default value of an uninitialized variable is problematic when including one file in another which uses the same variable name.

A variable can be destroyed by using the `unset` language construct.

For information on variable-related functions, see the [Variable Functions Reference](#ref.var).

## Predefined Variables

PHP provides a number of [predefined variables](#reserved.variables). PHP also provides an additional set of predefined arrays containing variables from the web server (if applicable), the environment, and user input. These arrays are automatically available in every scope. For this reason, they are often known as "superglobals". (There is no mechanism in PHP for user-defined superglobals.) Refer to the [list of superglobals](#language.variables.superglobals) for details.

> [!NOTE]
> Superglobals cannot be used as [variable variables](#language.variables.variable) inside functions or class methods.

If certain variables in [variables_order](#ini.variables-order) are not set, their appropriate PHP predefined arrays are also left empty.

## Variable scope

The scope of a variable is the context within which it is defined. PHP has a function scope and a global scope. Any variable defined outside a function is limited to the global scope. When a file is included, the code it contains inherits the variable scope of the line on which the include occurs.

<div class="example">

<div class="title">

Example of global variable scope

</div>

```
<?php
$a = 1;
include 'b.inc'; // Variable $a will be available within b.inc

    
```

</div>

Any variable created inside a named function or an [anonymous](#functions.anonymous) function is limited to the scope of the function body. However, [arrow functions](#functions.arrow) bind variables from the parent scope to make them available inside the body. If a file include occurs inside a function within the calling file, the variables contained in the called file will be available as if they had been defined inside the calling function.

<div class="example">

<div class="title">

Example of local variable scope

</div>

```
 

<?php
$a = 1; // global scope

function test()
{ 
    var_dump($a); // Variable $a is undefined as it refers to a local version of $a
}

test();

    
```

</div>

The example above will generate an undefined variable `E_WARNING` (or an `E_NOTICE` prior to PHP 8.0.0). This is because the echo statement refers to a local version of the `$a` variable, and it has not been assigned a value within this scope. Note that this is a little bit different from the C language in that global variables in C are automatically available to functions unless specifically overridden by a local definition. This can cause some problems in that people may inadvertently change a global variable. In PHP global variables must be declared global inside a function if they are going to be used in that function.

### The `global` keyword

The `global` keyword is used to bind a variable from a global scope into a local scope. The keyword can be used with a list of variables or a single variable. A local variable will be created referencing the global variable of the same name. If the global variable does not exist, the variable will be created in global scope and assigned `null`.

<div class="example">

<div class="title">

Using `global`

</div>

```
<?php
$a = 1;
$b = 2;

function Sum()
{
    global $a, $b;

    $b = $a + $b;
} 

Sum();
echo $b;

      
```

    3

          

</div>

By declaring `$a` and `$b` global within the function, all references to either variable will refer to the global version. There is no limit to the number of global variables that can be manipulated by a function.

A second way to access variables from the global scope is to use the special PHP-defined `$GLOBALS` array. The previous example can be rewritten as:

<div class="example">

<div class="title">

Using `$GLOBALS` instead of global

</div>

```
<?php
$a = 1;
$b = 2;

function Sum()
{
    $GLOBALS['b'] = $GLOBALS['a'] + $GLOBALS['b'];
} 

Sum();
echo $b;

     
```

</div>

The `$GLOBALS` array is an associative array with the name of the global variable being the key and the contents of that variable being the value of the array element. Notice how `$GLOBALS` exists in any scope, this is because `$GLOBALS` is a [superglobal](#language.variables.superglobals). Here's an example demonstrating the power of superglobals:

<div class="example">

<div class="title">

Example demonstrating superglobals and scope

</div>

```
<?php
function test_superglobal()
{
    echo $_POST['name'];
}

     
```

</div>

> [!NOTE]
> Using `global` keyword outside a function is not an error. It can be used if the file is included from inside a function.

### Using `static` variables

Another important feature of variable scoping is the *static* variable. A static variable exists only in a local function scope, but it does not lose its value when program execution leaves this scope. Consider the following example:

<div class="example">

<div class="title">

Example demonstrating need for static variables

</div>

```
<?php
function test()
{
    $a = 0;
    echo $a . PHP_EOL;
    $a++;
}

test();
test();
test();

     
```

</div>

This function is quite useless since every time it is called it sets `$a` to `0` and prints `0`. The `$a`++ which increments the variable serves no purpose since as soon as the function exits the `$a` variable disappears. To make a useful counting function which will not lose track of the current count, the `$a` variable is declared static:

<div class="example">

<div class="title">

Example use of static variables

</div>

```
<?php
function test()
{
    static $a = 0;
    echo $a . PHP_EOL;
    $a++;
}

test();
test();
test();

     
```

</div>

Now, `$a` is initialized only in first call of function and every time the `test()` function is called it will print the value of `$a` and increment it.

Static variables also provide one way to deal with recursive functions. The following simple function recursively counts to 10, using the static variable `$count` to know when to stop:

<div class="example">

<div class="title">

Static variables with recursive functions

</div>

```
<?php
function test()
{
    static $count = 0;

    $count++;
    echo $count . PHP_EOL;
    if ($count < 10) {
        test();
    }
    // Undo the increment, so $count is back to 0 once test() has finished
    // and a later call to test() counts from 1 again
    $count--;
}

test();

     
```

    1
    2
    3
    4
    5
    6
    7
    8
    9
    10

         

</div>

Prior to PHP 8.3.0, static variables could only be initialized using a constant expression. As of PHP 8.3.0, dynamic expressions (e.g. function calls) are also allowed:

<div class="example">

<div class="title">

Declaring static variables

</div>

```
<?php
function foo(){
    static $a = 0;          // correct
    static $b = 1+2;        // correct
    static $c = sqrt(121);  // correct as of PHP 8.3.0

    $a++;
    echo $a;
}

     
```

</div>

Static variables inside anonymous functions persist only within that specific function instance. If the anonymous function is recreated on each call, the static variable will be reinitialized.

<div class="example">

<div class="title">

Static variables in anonymous functions

</div>

```
<?php
function exampleFunction($input) {
    $result = (static function () use ($input) {
        static $counter = 0;
        $counter++;
        return "Input: $input, Counter: $counter\n";
    });

    return $result();
}

// Calls to exampleFunction will recreate the anonymous function, so the static
// variable does not retain its value.
echo exampleFunction('A'); // Outputs: Input: A, Counter: 1
echo exampleFunction('B'); // Outputs: Input: B, Counter: 1

    
```

</div>

As of PHP 8.1.0, when a method using static variables is inherited (but not overridden), the inherited method will now share static variables with the parent method. This means that static variables in methods now behave the same way as static properties.

As of PHP 8.3.0, static variables can be initialized with arbitrary expressions. This means that method calls, for example, can be used to initialize static variables.

<div class="example">

<div class="title">

Usage of static Variables in Inherited Methods

</div>

```
<?php
class Foo {
    public static function counter() {
        static $counter = 0;
        $counter++;
        return $counter;
    }
}
class Bar extends Foo {}
var_dump(Foo::counter()); // int(1)
var_dump(Foo::counter()); // int(2)
var_dump(Bar::counter()); // int(3), prior to PHP 8.1.0 int(1)
var_dump(Bar::counter()); // int(4), prior to PHP 8.1.0 int(2)

    
```

</div>

### References with `global` and `static` variables

PHP implements the [static](#language.variables.scope.static) and [global](#language.variables.scope.global) modifier for variables in terms of [ references](#language.references). For example, a true global variable imported inside a function scope with the `global` statement actually creates a reference to the global variable. This can lead to unexpected behaviour which the following example addresses:

<div class="informalexample">

```
<?php
function test_global_ref() {
    global $obj;
    $new = new stdClass;
    $obj = &$new;
}

function test_global_noref() {
    global $obj;
    $new = new stdClass;
    $obj = $new;
}

test_global_ref();
var_dump($obj);
test_global_noref();
var_dump($obj);

    
```

    NULL
    object(stdClass)#1 (0) {
    }

        

</div>

A similar behaviour applies to the `static` statement. References are not stored statically:

<div class="informalexample">

```
<?php
function &get_instance_ref() {
    static $obj;

    echo 'Static object: ';
    var_dump($obj);
    if (!isset($obj)) {
        $new = new stdClass;
        // Assign a reference to the static variable
        $obj = &$new;
    }
    if (!isset($obj->property)) {
        $obj->property = 1;
    } else {
        $obj->property++;
    }
    return $obj;
}

function &get_instance_noref() {
    static $obj;

    echo 'Static object: ';
    var_dump($obj);
    if (!isset($obj)) {
        $new = new stdClass;
        // Assign the object to the static variable
        $obj = $new;
    }
    if (!isset($obj->property)) {
        $obj->property = 1;
    } else {
        $obj->property++;
    }
    return $obj;
}

$obj1 = get_instance_ref();
$still_obj1 = get_instance_ref();
echo "\n";
$obj2 = get_instance_noref();
$still_obj2 = get_instance_noref();

    
```

    Static object: NULL
    Static object: NULL

    Static object: NULL
    Static object: object(stdClass)#3 (1) {
      ["property"]=>
      int(1)
    }

        

</div>

This example demonstrates that when assigning a reference to a static variable, it is not *remembered* when the `&get_instance_ref()` function is called a second time.

## Variable variables

Sometimes it is convenient to be able to have variable variable names. That is, a variable name which can be set and used dynamically. A normal variable is set with a statement such as:

<div class="informalexample">

```
<?php
$a = 'hello';
var_dump($a);

    
```

</div>

A variable variable takes the value of a variable and treats that as the name of a variable. In the above example, *hello*, can be used as the name of a variable by using two dollar signs. i.e.

<div class="informalexample">

```
<?php
$a = 'hello';
$$a = 'world';
var_dump($hello);

    
```

</div>

At this point two variables have been defined and stored in the PHP symbol tree: `$a` with contents "hello" and `$hello` with contents "world". Therefore, this statement:

<div class="informalexample">

```
<?php
$a = 'hello';
$$a = 'world';
echo "$a {$$a}";

    
```

</div>

produces the exact same output as:

<div class="informalexample">

```
<?php
$a = 'hello';
$$a = 'world';
echo "$a $hello";

    
```

</div>

i.e. they both produce: `hello world`.

In order to use variable variables with arrays, an ambiguity problem has to be resolved. That is, if the parser sees `$$a[1]` then it needs to know if `$a[1]` was meant to be used as a variable, or if `$$a` was wanted as the variable and then the `[1]` index from that variable. The syntax for resolving this ambiguity is: `${$a[1]}` for the first case and `${$a}[1]` for the second.

Class properties may also be accessed using variable property names. The variable property name will be resolved within the scope from which the call is made. For instance, if there is an expression such as `$foo->$bar`, then the local scope will be examined for `$bar` and its value will be used as the name of the property of `$foo`. This is also true if `$bar` is an array access.

Curly braces may also be used to clearly delimit the property name. They are most useful when accessing values within a property that contains an array, when the property name is made of multiple parts, or when the property name contains characters that are not otherwise valid (e.g. from `json_decode` or [SimpleXML](#book.simplexml)).

<div class="example">

<div class="title">

Variable property example

</div>

```
<?php
class Foo {
    public $bar = 'I am bar.';
    public $arr = ['I am A.', 'I am B.', 'I am C.'];
    public $r   = 'I am r.';
}

$foo = new Foo();
$bar = 'bar';
$baz = ['foo', 'bar', 'baz', 'quux'];
echo $foo->$bar . "\n";
echo $foo->{$baz[1]} . "\n";

$start = 'b';
$end   = 'ar';
echo $foo->{$start . $end} . "\n";

$arr = 'arr';
echo $foo->{$arr[1]} . "\n";
echo $foo->{$arr}[1] . "\n";

     
```

    I am bar.
    I am bar.
    I am bar.
    I am r.
    I am B.

         

</div>

> [!WARNING]
> Please note that variable variables cannot be used with PHP's [Superglobal arrays](#language.variables.superglobals) within functions or class methods. The variable `$this` is also a special variable that cannot be referenced dynamically.

## Variables From External Sources

### HTML Forms (GET and POST)

When a form is submitted to a PHP script, the information from that form is automatically made available to the script. There are few ways to access this information, for example:

<div class="example">

<div class="title">

A simple HTML form

</div>

```
<form action="foo.php" method="post">
    Name:  <input type="text" name="username" /><br />
    Email: <input type="text" name="email" /><br />
    <input type="submit" name="submit" value="Submit me!" />
</form>

      
```

</div>

There are only two ways to access data from HTML forms. Currently available methods are listed below:

<div class="example">

<div class="title">

Accessing data from a simple POST HTML form

</div>

```
<?php
echo $_POST['username'];
echo $_REQUEST['username'];

      
```

</div>

Using a GET form is similar except the appropriate GET predefined variable can be used instead. GET also applies to the `QUERY_STRING` (the information after the '?' in a URL). So, for example, `http://www.example.com/test.php?id=3` contains GET data which is accessible with `$_GET['id']`. See also `$_REQUEST`.

> [!NOTE]
> Dots and spaces in variable names are converted to underscores. For example `<input name="a.b" />` becomes `$_REQUEST["a_b"]`.

PHP also understands arrays in the context of form variables (see the [related faq](#faq.html)). For example, related variables may be grouped together, or this feature may be used to retrieve values from a multiple select input. For example, let's post a form to itself and upon submission display the data:

<div class="example">

<div class="title">

More complex form variables

</div>

```
<?php
if ($_POST) {
    echo '<pre>';
    echo htmlspecialchars(print_r($_POST, true));
    echo '</pre>';
}
?>
<form action="" method="post">
    Name:  <input type="text" name="personal[name]" /><br />
    Email: <input type="text" name="personal[email]" /><br />
    Beer: <br />
    <select multiple name="beer[]">
        <option value="warthog">Warthog</option>
        <option value="guinness">Guinness</option>
        <option value="stuttgarter">Stuttgarter Schwabenbräu</option>
    </select><br />
    <input type="submit" value="submit me!" />
</form>

      
```

</div>

> [!NOTE]
> If an external variable name begins with a valid array syntax, trailing characters are silently ignored. For example, `<input name="foo[bar]baz">` becomes `$_REQUEST['foo']['bar']`.

#### IMAGE SUBMIT variable names

When submitting a form, it is possible to use an image instead of the standard submit button with a tag like:

<div class="informalexample">

```
<input type="image" src="image.gif" name="sub" />

      
```

</div>

When the user clicks somewhere on the image, the accompanying form will be transmitted to the server with two additional variables, `sub_x` and `sub_y`. These contain the coordinates of the user click within the image. The experienced may note that the actual variable names sent by the browser contains a period rather than an underscore, but PHP converts the period to an underscore automatically.

### HTTP Cookies

PHP transparently supports HTTP cookies as defined by [RFC 6265](https://datatracker.ietf.org/doc/html/rfc6265). Cookies are a mechanism for storing data in the remote browser and thus tracking or identifying return users. It is possible to set cookies using the `setcookie` function. Cookies are part of the HTTP header, so the SetCookie function must be called before any output is sent to the browser. This is the same restriction as for the `header` function. Cookie data is then available in the appropriate cookie data arrays, such as `$_COOKIE` as well as in `$_REQUEST`. See the `setcookie` manual page for more details and examples.

> [!NOTE]
> As of PHP 7.2.34, 7.3.23 and 7.4.11, respectively, the *names* of incoming cookies are no longer url-decoded for security reasons.

If multiple values should be assigned to a single cookie variable, they can be assigned as an array. For example:

<div class="informalexample">

```
<?php
setcookie("MyCookie[foo]", 'Testing 1', time()+3600);
setcookie("MyCookie[bar]", 'Testing 2', time()+3600);

     
```

</div>

That will create two separate cookies although `MyCookie` will now be a single array in the script. If just one cookie should be set with multiple values, consider using `serialize` or `explode` on the value first.

Note that a cookie will replace a previous cookie by the same name in the browser unless the path or domain is different. So, for a shopping cart application a counter may be kept, and passed along. I.e.

<div class="example">

<div class="title">

A `setcookie` example

</div>

```
<?php
if (isset($_COOKIE['count'])) {
    $count = $_COOKIE['count'] + 1;
} else {
    $count = 1;
}
setcookie('count', $count, time()+3600);
setcookie("Cart[$count]", $item, time()+3600);

     
```

</div>

### Dots in incoming variable names

Typically, PHP does not alter the names of variables when they are passed into a script. However, it should be noted that the dot (period, full stop) is not a valid character in a PHP variable name. For the reason, look at it:

```
<?php
$varname.ext;  /* invalid variable name */

     
```

Now, what the parser sees is a variable named `$varname`, followed by the string concatenation operator, followed by the barestring (i.e. unquoted string which doesn't match any known key or reserved words) 'ext'. Obviously, this doesn't have the intended result.

For this reason, it is important to note that PHP will automatically replace any dots in incoming variable names with underscores.

### Determining variable types

Because PHP determines the types of variables and converts them (generally) as needed, it is not always obvious what type a given variable is at any one time. PHP includes several functions which find out what type a variable is, such as: `gettype`, `is_array`, `is_float`, `is_int`, `is_object`, and `is_string`. See also the chapter on [Types](#language.types).

HTTP being a text protocol, most, if not all, content that comes in [Superglobal arrays](#language.variables.superglobals), like `$_POST` and `$_GET` will remain as strings. PHP will not try to convert values to a specific type. In the example below, `$_GET["var1"]` will contain the string "null" and `$_GET["var2"]`, the string "123".

    /index.php?var1=null&var2=123

          

### Changelog

| Version | Description |
|----|----|
| 7.2.34, 7.3.23, 7.4.11 | The *names* of incoming cookies are no longer url-decoded for security reasons. |
