<!-- Source: PHP Documentation, php/doc-en, language/oop5/anonymous.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Anonymous classes

Anonymous classes are useful when simple, one-off objects need to be created.

<div class="informalexample">

```
<?php

// Using an explicit class
class Logger
{
    public function log($msg)
    {
        echo $msg;
    }
}

$util->setLogger(new Logger());

// Using an anonymous class
$util->setLogger(new class {
    public function log($msg)
    {
        echo $msg;
    }
});

  
```

</div>

They can pass arguments through to their constructors, extend other classes, implement interfaces, and use traits just like a normal class can:

<div class="informalexample">

```
<?php

class SomeClass {}
interface SomeInterface {}
trait SomeTrait {}

var_dump(new class(10) extends SomeClass implements SomeInterface {
    private $num;

    public function __construct($num)
    {
        $this->num = $num;
    }

    use SomeTrait;
});

  
```

    object(class@anonymous)#1 (1) {
      ["Command line code0x104c5b612":"class@anonymous":private]=>
      int(10)
    }

      

</div>

Nesting an anonymous class within another class does not give it access to any private or protected methods or properties of that outer class. In order to use the outer class' protected properties or methods, the anonymous class can extend the outer class. To use the private properties of the outer class in the anonymous class, they must be passed through its constructor:

<div class="informalexample">

```
<?php

class Outer
{
    private $prop = 1;
    protected $prop2 = 2;

    protected function func1()
    {
        return 3;
    }

    public function func2()
    {
        return new class($this->prop) extends Outer {
            private $prop3;

            public function __construct($prop)
            {
                $this->prop3 = $prop;
            }

            public function func3()
            {
                return $this->prop2 + $this->prop3 + $this->func1();
            }
        };
    }
}

echo (new Outer)->func2()->func3();

  
```

    6

      

</div>

All objects created by the same anonymous class declaration are instances of that very class.

<div class="informalexample">

```
<?php
function anonymous_class()
{
    return new class {};
}

if (get_class(anonymous_class()) === get_class(anonymous_class())) {
    echo 'same class';
} else {
    echo 'different class';
}
 
```

    same class

      

</div>

> [!NOTE]
> Note that anonymous classes are assigned a name by the engine, as demonstrated in the following example. This name has to be regarded as an implementation detail, which should not be relied upon.
>
> <div class="informalexample">
>
> ```
> <?php
> echo get_class(new class {});
>
>   
> ```
>
>     class@anonymous/in/oNi1A0x7f8636ad2021
>
>        
>
> </div>

## Readonly anonymous classes

As of PHP 8.3.0, the `readonly` modifier can be applied to anonymous classes.

<div id="language.oop5.anonymous.readonly.example" class="example">

<div class="title">

Defining a readonly anonymous class

</div>

```
    
<?php
// Using an anonymous class
var_dump(new readonly class('[DEBUG]') {
    public function __construct(private string $prefix)
    {
    }

    public function log($msg)
    {
        echo $this->prefix . ' ' . $msg;
    }
});

   
```

</div>
