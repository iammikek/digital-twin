<!-- Source: PHP Documentation, php/doc-en, language/predefined/iterator/rewind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Iterator::rewind

Rewind the Iterator to the first element

# Description

    void Iterator::rewind()

Rewinds back to the first element of the Iterator.

> [!NOTE]
> This is the *first* method called when starting a [`foreach`](#control-structures.foreach) loop. It will *not* be executed *after* [`foreach`](#control-structures.foreach) loops.
>
> As [`foreach`](#control-structures.foreach) always calls this method before starting iteration, manually advancing the iterator position (for example via SplFileObject::seek) will be reset.
>
> To iterate without rewinding the iterator, wrap it in a `NoRewindIterator`.

# Parameters

# Return Values

Any returned value is ignored.
