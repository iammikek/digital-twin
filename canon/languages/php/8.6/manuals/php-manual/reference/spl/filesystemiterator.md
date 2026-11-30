<!-- Source: PHP Documentation, php/doc-en, reference/spl/filesystemiterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The Filesystem iterator

</div>

# Class synopsis

<div data-wrapper="1" role="class">

FilesystemIterator

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

DirectoryIterator

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

FilesystemIterator::CURRENT_MODE_MASK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

FilesystemIterator::CURRENT_AS_PATHNAME

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

FilesystemIterator::CURRENT_AS_FILEINFO

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

FilesystemIterator::CURRENT_AS_SELF

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

FilesystemIterator::KEY_MODE_MASK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

FilesystemIterator::KEY_AS_PATHNAME

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

FilesystemIterator::FOLLOW_SYMLINKS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

FilesystemIterator::KEY_AS_FILENAME

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

FilesystemIterator::NEW_CURRENT_AND_KEY

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

FilesystemIterator::OTHER_MODE_MASK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

FilesystemIterator::SKIP_DOTS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

FilesystemIterator::UNIX_PATHS

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`FilesystemIterator::CURRENT_AS_PATHNAME`  
Makes FilesystemIterator::current return the pathname.

`FilesystemIterator::CURRENT_AS_FILEINFO`  
Makes FilesystemIterator::current return an `SplFileInfo` instance.

`FilesystemIterator::CURRENT_AS_SELF`  
Makes FilesystemIterator::current return \$this (the FilesystemIterator).

`FilesystemIterator::CURRENT_MODE_MASK`  
Masks FilesystemIterator::current

`FilesystemIterator::KEY_AS_PATHNAME`  
Makes FilesystemIterator::key return the pathname.

`FilesystemIterator::KEY_AS_FILENAME`  
Makes FilesystemIterator::key return the filename.

`FilesystemIterator::FOLLOW_SYMLINKS`  
Makes RecursiveDirectoryIterator::hasChildren follow symlinks.

`FilesystemIterator::KEY_MODE_MASK`  
Masks FilesystemIterator::key

`FilesystemIterator::NEW_CURRENT_AND_KEY`  
Same as `FilesystemIterator::KEY_AS_FILENAME | FilesystemIterator::CURRENT_AS_FILEINFO`.

`FilesystemIterator::OTHER_MODE_MASK`  
Mask used for FilesystemIterator::getFlags and FilesystemIterator::setFlags.

`FilesystemIterator::SKIP_DOTS`  
Skips dot files (`.` and `..`).

`FilesystemIterator::UNIX_PATHS`  
Makes paths use Unix-style forward slash irrespective of system default. Note that the `path` that is passed to the constructor is not modified.

</div>

# Changelog

| Version | Description |
|---------|-------------|
