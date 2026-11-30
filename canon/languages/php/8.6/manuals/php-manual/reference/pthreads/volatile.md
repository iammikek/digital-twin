<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/volatile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `Volatile` class is new to pthreads v3. Its introduction is a consequence of the new immutability semantics of `Threaded` members of `Threaded` classes. The `Volatile` class enables for mutability of its `Threaded` members, and is also used to store PHP arrays in `Threaded` contexts.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Volatile

</div>

<div data-wrapper="1" role="class">

Volatile

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

Threaded

</div>

<div data-wrapper="1" role="class">

Collectable

</div>

<div data-wrapper="1" role="class">

Traversable

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Examples

<div id="volatile.example.immutable" class="example" role="class">

<div class="title">

New immutability semantics of Threaded

</div>

```
<?php

class Task extends Threaded
{
    public function __construct()
    {
        $this->data = new Threaded();

        // attempt to overwrite a Threaded property of a Threaded class (invalid)
        $this->data = new stdClass();
    }
}

var_dump((new Task())->data);

    
```

    RuntimeException: Threaded members previously set to Threaded objects are immutable, cannot overwrite data in %s:%d

        

</div>

<div id="volatile.example.basic" class="example" role="class">

<div class="title">

Volatile use-case

</div>

```
<?php

class Task extends Volatile
{
    public function __construct()
    {
        $this->data = new Threaded();

        // attempt to overwrite a Threaded property of a Volatile class (valid)
        $this->data = new stdClass();
    }
}

var_dump((new Task())->data);

    
```

    object(stdClass)#3 (0) {
    }

        

</div>
