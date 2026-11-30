<!-- Source: PHP Documentation, php/doc-en, language/predefined/serializable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Interface for customized serializing.

</div>

<div data-wrapper="1" role="class">

Classes that implement this interface no longer support [\_\_sleep()](#object.sleep) and [\_\_wakeup()](#object.wakeup). The serialize method is called whenever an instance needs to be serialized. This does not invoke \_\_destruct or have any other side effect unless programmed inside the method. When the data is unserialized the class is known and the appropriate unserialize method is called as a constructor instead of calling \_\_construct. The constructor can be called from within the unserialize method if desired.

</div>

> [!WARNING]
> As of PHP 8.1.0, a class which implements Serializable without also implementing [\_\_serialize()](#object.serialize) and [\_\_unserialize()](#object.unserialize) will generate a deprecation warning.

<div data-wrapper="1" role="class">

New code should use the [\_\_serialize()](#object.serialize) and [\_\_unserialize()](#object.unserialize) magic methods instead, available as of PHP 7.4.0. When a class declares both them and this interface, `serialize` always uses [\_\_serialize()](#object.serialize) and never reaches Serializable::serialize. Unserializing is decided by the format of the data instead: a payload written by PHP 7.4.0 or later is read by [\_\_unserialize()](#object.unserialize), one written before it is still read by Serializable::unserialize. Implementing Serializable therefore remains of use for reading such older payloads, and for satisfying a Serializable type declaration; declaring all four methods covers every case, and avoids the deprecation notice.

</div>

> [!NOTE]
> The magic methods have no interface of their own, so a class which declares them without implementing Serializable is not an instance of it. `method_exists` is the way to detect them.

# Interface synopsis

<div data-wrapper="1" role="class">

Serializable

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Examples

<div id="serializable.example.basic" class="example" role="class">

<div class="title">

Supporting PHP 7.1.0 through 7.3.0

</div>

The magic methods carry the serialized form, and the interface methods delegate to them, so that a single representation serves both.

```
<?php
class Task implements Serializable
{
    private $label;

    public function __construct($label)
    {
        $this->label = $label;
    }

    public function __serialize(): array
    {
        return ['label' => $this->label];
    }

    public function __unserialize(array $data): void
    {
        $this->label = $data['label'];
    }

    // Never called as of PHP 7.4.0
    public function serialize()
    {
        return serialize($this->__serialize());
    }

    // Still called as of PHP 7.4.0, for data written before it
    public function unserialize($data)
    {
        $this->__unserialize(unserialize($data));
    }
}

var_dump(serialize(new Task('deploy')));
?>

    
```

    string(40) "O:4:"Task":1:{s:5:"label";s:6:"deploy";}"

        

Prior to PHP 7.4.0, the same code serializes through the interface instead, and outputs `string(47) "C:4:"Task":31:{a:1:{s:5:"label";s:6:"deploy";}}"`.

</div>
