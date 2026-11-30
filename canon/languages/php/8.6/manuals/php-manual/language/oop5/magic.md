<!-- Source: PHP Documentation, php/doc-en, language/oop5/magic.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Magic Methods

Magic methods are special methods which override PHP's default action when certain actions are performed on an object.

> [!CAUTION]
> All method names starting with `__` are reserved by PHP. Therefore, it is not recommended to use such method names unless overriding PHP's behavior.

The following method names are considered magical: [\_\_construct()](#object.construct), [\_\_destruct()](#object.destruct), [\_\_call()](#object.call), [\_\_callStatic()](#object.callstatic), [\_\_get()](#object.get), [\_\_set()](#object.set), [\_\_isset()](#object.isset), [\_\_unset()](#object.unset), [\_\_serialize()](#object.serialize), [\_\_unserialize()](#object.unserialize), [\_\_sleep()](#object.sleep), [\_\_wakeup()](#object.wakeup), [\_\_toString()](#object.tostring), [\_\_invoke()](#object.invoke), [\_\_set_state()](#object.set-state), [\_\_clone()](#object.clone), and [\_\_debugInfo()](#object.debuginfo).

> [!WARNING]
> All magic methods, with the exception of [\_\_construct()](#object.construct), [\_\_destruct()](#object.destruct), and [\_\_clone()](#object.clone), *must* be declared as `public`, otherwise an `E_WARNING` is emitted. Prior to PHP 8.0.0, no diagnostic was emitted for the magic methods [\_\_sleep()](#object.sleep), [\_\_wakeup()](#object.wakeup), [\_\_serialize()](#object.serialize), [\_\_unserialize()](#object.unserialize), and [\_\_set_state()](#object.set-state).

> [!WARNING]
> If type declarations are used in the definition of a magic method, they must be identical to the signature described in this document. Otherwise, a fatal error is emitted. Prior to PHP 8.0.0, no diagnostic was emitted. However, [\_\_construct()](#object.construct) and [\_\_destruct()](#object.destruct) must not declare a return type; otherwise a fatal error is emitted.

## [\_\_serialize()](#object.serialize) and [\_\_unserialize()](#object.unserialize)

    array __serialize()

    void __unserialize(array $data)

`serialize` checks if the class has a function with the magic name [\_\_serialize()](#object.serialize). If so, that function is executed prior to any serialization. It must construct and return an associative array of key/value pairs that represent the serialized form of the object. If no array is returned a `TypeError` will be thrown.

> [!NOTE]
> If both [\_\_serialize()](#object.serialize) and [\_\_sleep()](#object.sleep) are defined in the same object, only [\_\_serialize()](#object.serialize) will be called. [\_\_sleep()](#object.sleep) will be ignored. If the object implements the [Serializable](#class.serializable) interface, the interface's `serialize()` method will be ignored and [\_\_serialize()](#object.serialize) used instead.

The intended use of [\_\_serialize()](#object.serialize) is to define a serialization-friendly arbitrary representation of the object. Elements of the array may correspond to properties of the object but that is not required.

Conversely, `unserialize` checks for the presence of a function with the magic name [\_\_unserialize()](#object.unserialize). If present, this function will be passed the restored array that was returned from [\_\_serialize()](#object.serialize). It may then restore the properties of the object from that array as appropriate.

> [!NOTE]
> If both [\_\_unserialize()](#object.unserialize) and [\_\_wakeup()](#object.wakeup) are defined in the same object, only [\_\_unserialize()](#object.unserialize) will be called. [\_\_wakeup()](#object.wakeup) will be ignored.

> [!NOTE]
> This feature is available as of PHP 7.4.0.

<div class="example">

<div class="title">

Serialize and unserialize

</div>

```
<?php
class Connection
{
    protected $link;
    private $dsn, $username, $password;

    public function __construct($dsn, $username, $password)
    {
        $this->dsn = $dsn;
        $this->username = $username;
        $this->password = $password;
        $this->connect();
    }

    private function connect()
    {
        $this->link = new PDO($this->dsn, $this->username, $this->password);
    }

    public function __serialize(): array
    {
        return [
          'dsn' => $this->dsn,
          'user' => $this->username,
          'pass' => $this->password,
        ];
    }

    public function __unserialize(array $data): void
    {
        $this->dsn = $data['dsn'];
        $this->username = $data['user'];
        $this->password = $data['pass'];

        $this->connect();
    }
}?>

    
```

</div>

## [\_\_sleep()](#object.sleep) and [\_\_wakeup()](#object.wakeup)

> [!WARNING]
> This serialization mechanism is soft-deprecated as of PHP 8.5.0. It is maintained for backward compatibility. However, new and existing code should be migrated to use the [\_\_serialize()](#object.serialize) and [\_\_unserialize()](#object.unserialize) magic methods instead.

    array __sleep()

    void __wakeup()

`serialize` checks if the class has a function with the magic name [\_\_sleep()](#object.sleep). If so, that function is executed prior to any serialization. It can clean up the object and is supposed to return an array with the names of all variables of that object that should be serialized. If the method doesn't return anything then `null` is serialized and `E_NOTICE` is issued.

> [!NOTE]
> It is not possible for [\_\_sleep()](#object.sleep) to return names of private properties in parent classes. Doing this will result in an `E_NOTICE` level error. Use [\_\_serialize()](#object.serialize) instead.

> [!NOTE]
> As of PHP 8.0.0, returning a value which is not an array from [\_\_sleep()](#object.sleep) generates a warning. Previously, it generated a notice.

The intended use of [\_\_sleep()](#object.sleep) is to commit pending data or perform similar cleanup tasks. Also, the function is useful if a very large object doesn't need to be saved completely.

Conversely, `unserialize` checks for the presence of a function with the magic name [\_\_wakeup()](#object.wakeup). If present, this function can reconstruct any resources that the object may have.

The intended use of [\_\_wakeup()](#object.wakeup) is to reestablish any database connections that may have been lost during serialization and perform other reinitialization tasks.

<div class="example">

<div class="title">

Sleep and wakeup

</div>

```
<?php
class Connection
{
    protected $link;
    private $dsn, $username, $password;

    public function __construct($dsn, $username, $password)
    {
        $this->dsn = $dsn;
        $this->username = $username;
        $this->password = $password;
        $this->connect();
    }

    private function connect()
    {
        $this->link = new PDO($this->dsn, $this->username, $this->password);
    }

    public function __sleep()
    {
        return array('dsn', 'username', 'password');
    }

    public function __wakeup()
    {
        $this->connect();
    }
}?>

   
```

</div>

## [\_\_toString()](#object.tostring)

    string __toString()

The [\_\_toString()](#object.tostring) method allows a class to decide how it will react when it is treated like a string. For example, what `echo $obj;` will print.

> [!WARNING]
> As of PHP 8.0.0, the return value follows standard PHP type semantics, meaning it will be coerced into a `string` if possible and if [strict typing](#language.types.declarations.strict) is disabled.
>
> A Stringable object will *not* be accepted by a `string` type declaration if [strict typing](#language.types.declarations.strict) is enabled. If such behaviour is wanted the type declaration must accept Stringable and `string` via a union type.
>
> As of PHP 8.0.0, any class that contains a [\_\_toString()](#object.tostring) method will also implicitly implement the Stringable interface, and will thus pass type checks for that interface. Explicitly implementing the interface anyway is recommended.
>
> In PHP 7.4, the returned value *must* be a `string`, otherwise an `Error` is thrown.
>
> Prior to PHP 7.4.0, the returned value *must* be a `string`, otherwise a fatal `E_RECOVERABLE_ERROR` is emitted.

> [!WARNING]
> It was not possible to throw an exception from within a [\_\_toString()](#object.tostring) method prior to PHP 7.4.0. Doing so will result in a fatal error.

<div class="example">

<div class="title">

Simple example

</div>

```
<?php
// Declare a simple class
class TestClass
{
    public $foo;

    public function __construct($foo)
    {
        $this->foo = $foo;
    }

    public function __toString()
    {
        return $this->foo;
    }
}

$class = new TestClass('Hello');
echo $class;
?>

    
```

    Hello

        

</div>

## [\_\_invoke()](#object.invoke)

    mixed __invoke($values)

The [\_\_invoke()](#object.invoke) method is called when a script tries to call an object as a function.

<div class="example">

<div class="title">

Using [\_\_invoke()](#object.invoke)

</div>

```
<?php
class CallableClass
{
    public function __invoke($x)
    {
        var_dump($x);
    }
}
$obj = new CallableClass;
$obj(5);
var_dump(is_callable($obj));
?>

    
```

    int(5)
    bool(true)

        

</div>

<div class="example">

<div class="title">

Using [\_\_invoke()](#object.invoke)

</div>

```
<?php
class Sort
{
    private $key;

    public function __construct(string $key)
    {
        $this->key = $key;
    }

    public function __invoke(array $a, array $b): int
    {
        return $a[$this->key] <=> $b[$this->key];
    }
}

$customers = [
    ['id' => 1, 'first_name' => 'John', 'last_name' => 'Do'],
    ['id' => 3, 'first_name' => 'Alice', 'last_name' => 'Gustav'],
    ['id' => 2, 'first_name' => 'Bob', 'last_name' => 'Filipe']
];

// sort customers by first name
usort($customers, new Sort('first_name'));
print_r($customers);

// sort customers by last name
usort($customers, new Sort('last_name'));
print_r($customers);
?>

    
```

    Array
    (
        [0] => Array
            (
                [id] => 3
                [first_name] => Alice
                [last_name] => Gustav
            )

        [1] => Array
            (
                [id] => 2
                [first_name] => Bob
                [last_name] => Filipe
            )

        [2] => Array
            (
                [id] => 1
                [first_name] => John
                [last_name] => Do
            )

    )
    Array
    (
        [0] => Array
            (
                [id] => 1
                [first_name] => John
                [last_name] => Do
            )

        [1] => Array
            (
                [id] => 2
                [first_name] => Bob
                [last_name] => Filipe
            )

        [2] => Array
            (
                [id] => 3
                [first_name] => Alice
                [last_name] => Gustav
            )

    )

        

</div>

## [\_\_set_state()](#object.set-state)

    object __set_state(array $properties)

This [static](#language.oop5.static) method is called for classes exported by `var_export`.

The only parameter of this method is an array containing exported properties in the form `['property' => value, ...]`.

<div class="example">

<div class="title">

Using [\_\_set_state()](#object.set-state)

</div>

```
<?php

class A
{
    public $var1;
    public $var2;

    public static function __set_state($an_array)
    {
        $obj = new A;
        $obj->var1 = $an_array['var1'];
        $obj->var2 = $an_array['var2'];
        return $obj;
    }
}

$a = new A;
$a->var1 = 5;
$a->var2 = 'foo';

$b = var_export($a, true);
var_dump($b);
eval('$c = ' . $b . ';');
var_dump($c);
?>

    
```

    string(60) "A::__set_state(array(
       'var1' => 5,
       'var2' => 'foo',
    ))"
    object(A)#2 (2) {
      ["var1"]=>
      int(5)
      ["var2"]=>
      string(3) "foo"
    }

        

</div>

> [!NOTE]
> When exporting an object, `var_export` does not check whether [\_\_set_state()](#object.set-state) is implemented by the object's class, so re-importing objects will result in an `Error` exception, if \_\_set_state() is not implemented. Particularly, this affects some internal classes.
>
> It is the responsibility of the programmer to verify that only objects whose class implements \_\_set_state will be re-imported.

## [\_\_debugInfo()](#object.debuginfo)

    array __debugInfo()

This method is called by `var_dump` when dumping an object to get the properties that should be shown. If the method isn't defined on an object, then all public, protected and private properties will be shown.

As of PHP 8.5.0, returning `null` from [\_\_debugInfo()](#object.debuginfo) is deprecated. Return an empty `array` instead.

<div class="example">

<div class="title">

Using [\_\_debugInfo()](#object.debuginfo)

</div>

```
<?php
class C {
    private $prop;

    public function __construct($val) {
        $this->prop = $val;
    }

    public function __debugInfo() {
        return [
            'propSquared' => $this->prop ** 2,
        ];
    }
}

var_dump(new C(42));
?>

    
```

    object(C)#1 (1) {
      ["propSquared"]=>
      int(1764)
    }

        

</div>
