<!-- Source: PHP Documentation, php/doc-en, language/oop5/final.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Final Keyword

The final keyword prevents child classes from overriding a method, property, or constant by prefixing the definition with `final`. If the class itself is being defined final then it cannot be extended.

<div class="example">

<div class="title">

Final methods example

</div>

```
<?php
class BaseClass {
   public function test() {
       echo "BaseClass::test() called\n";
   }
   
   final public function moreTesting() {
       echo "BaseClass::moreTesting() called\n";
   }
}

class ChildClass extends BaseClass {
   public function moreTesting() {
       echo "ChildClass::moreTesting() called\n";
   }
}
// Results in Fatal error: Cannot override final method BaseClass::moreTesting()
?> 

   
```

</div>

<div class="example">

<div class="title">

Final class example

</div>

```
<?php
final class BaseClass {
   public function test() {
       echo "BaseClass::test() called\n";
   }

   // As the class is already final, the final keyword is redundant
   final public function moreTesting() {
       echo "BaseClass::moreTesting() called\n";
   }
}

class ChildClass extends BaseClass {
}
// Results in Fatal error: Class ChildClass may not inherit from final class (BaseClass)
?> 

   
```

</div>

<div class="example">

<div class="title">

Final property example as of PHP 8.4.0

</div>

```
<?php
class BaseClass {
   final protected string $test;
}

class ChildClass extends BaseClass {
    public string $test;
}
// Results in Fatal error: Cannot override final property BaseClass::$test
?>

  
```

</div>

<div id="language.oop5.final.example.php81" class="example">

<div class="title">

Final constants example as of PHP 8.1.0

</div>

```
<?php
class Foo
{
    final public const X = "foo";
}

class Bar extends Foo
{
    public const X = "bar";
}

// Fatal error: Bar::X cannot override final constant Foo::X
?>

  
```

</div>

> [!NOTE]
> As of PHP 8.0.0, private methods may not be declared final except for the [constructor](#language.oop5.decon.constructor).

> [!NOTE]
> A property that is declared [`private(set)`](#language.oop5.visibility-members-aviz) is implicitly `final`.
