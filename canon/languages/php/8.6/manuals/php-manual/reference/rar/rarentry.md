<!-- Source: PHP Documentation, php/doc-en, reference/rar/rarentry.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A RAR entry, representing a directory or a compressed file inside a RAR archive.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

RarEntry

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

RarEntry

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::HOST_MSDOS

</div>

<div data-wrapper="1" role="class">

0

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::HOST_OS2

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::HOST_WIN32

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::HOST_UNIX

</div>

<div data-wrapper="1" role="class">

3

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::HOST_MACOS

</div>

<div data-wrapper="1" role="class">

4

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::HOST_BEOS

</div>

<div data-wrapper="1" role="class">

5

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_WIN_READONLY

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_WIN_HIDDEN

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_WIN_SYSTEM

</div>

<div data-wrapper="1" role="class">

4

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_WIN_DIRECTORY

</div>

<div data-wrapper="1" role="class">

16

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_WIN_ARCHIVE

</div>

<div data-wrapper="1" role="class">

32

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_WIN_DEVICE

</div>

<div data-wrapper="1" role="class">

64

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_WIN_NORMAL

</div>

<div data-wrapper="1" role="class">

128

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_WIN_TEMPORARY

</div>

<div data-wrapper="1" role="class">

256

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_WIN_SPARSE_FILE

</div>

<div data-wrapper="1" role="class">

512

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_WIN_REPARSE_POINT

</div>

<div data-wrapper="1" role="class">

1024

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_WIN_COMPRESSED

</div>

<div data-wrapper="1" role="class">

2048

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_WIN_OFFLINE

</div>

<div data-wrapper="1" role="class">

4096

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_WIN_NOT_CONTENT_INDEXED

</div>

<div data-wrapper="1" role="class">

8192

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_WIN_ENCRYPTED

</div>

<div data-wrapper="1" role="class">

16384

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_WIN_VIRTUAL

</div>

<div data-wrapper="1" role="class">

65536

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_WORLD_EXECUTE

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_WORLD_WRITE

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_WORLD_READ

</div>

<div data-wrapper="1" role="class">

4

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_GROUP_EXECUTE

</div>

<div data-wrapper="1" role="class">

8

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_GROUP_WRITE

</div>

<div data-wrapper="1" role="class">

16

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_GROUP_READ

</div>

<div data-wrapper="1" role="class">

32

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_OWNER_EXECUTE

</div>

<div data-wrapper="1" role="class">

64

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_OWNER_WRITE

</div>

<div data-wrapper="1" role="class">

128

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_OWNER_READ

</div>

<div data-wrapper="1" role="class">

256

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_STICKY

</div>

<div data-wrapper="1" role="class">

512

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_SETGID

</div>

<div data-wrapper="1" role="class">

1024

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_SETUID

</div>

<div data-wrapper="1" role="class">

2048

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_FINAL_QUARTET

</div>

<div data-wrapper="1" role="class">

61440

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_FIFO

</div>

<div data-wrapper="1" role="class">

4096

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_CHAR_DEV

</div>

<div data-wrapper="1" role="class">

8192

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_DIRECTORY

</div>

<div data-wrapper="1" role="class">

16384

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_BLOCK_DEV

</div>

<div data-wrapper="1" role="class">

24576

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_REGULAR_FILE

</div>

<div data-wrapper="1" role="class">

32768

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_SYM_LINK

</div>

<div data-wrapper="1" role="class">

40960

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RarEntry::ATTRIBUTE_UNIX_SOCKET

</div>

<div data-wrapper="1" role="class">

49152

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`RarEntry::HOST_MSDOS`  
If the return value of RarEntry::getHostOs equals this constant, MS-DOS was used to add this entry. Use instead of `RAR_HOST_MSDOS`.

`RarEntry::HOST_OS2`  
If the return value of RarEntry::getHostOs equals this constant, OS/2 was used to add this entry. Intended to replace `RAR_HOST_OS2`.

`RarEntry::HOST_WIN32`  
If the return value of RarEntry::getHostOs equals this constant, Microsoft Windows was used to add this entry. Intended to replace `RAR_HOST_WIN32`.

`RarEntry::HOST_UNIX`  
If the return value of RarEntry::getHostOs equals this constant, an unspecified UNIX OS was used to add this entry. Intended to replace `RAR_HOST_UNIX`.

`RarEntry::HOST_MACOS`  
If the return value of RarEntry::getHostOs equals this constant, Mac OS was used to add this entry.

`RarEntry::HOST_BEOS`  
If the return value of RarEntry::getHostOs equals this constant, BeOS was used to add this entry. Intended to replace `RAR_HOST_BEOS`.

`RarEntry::ATTRIBUTE_WIN_READONLY`  
Bit that represents a Windows entry with a read-only attribute. To be used with RarEntry::getAttr on entries whose host OS is Microsoft Windows.

`RarEntry::ATTRIBUTE_WIN_HIDDEN`  
Bit that represents a Windows entry with a hidden attribute. To be used with RarEntry::getAttr on entries whose host OS is Microsoft Windows.

`RarEntry::ATTRIBUTE_WIN_SYSTEM`  
Bit that represents a Windows entry with a system attribute. To be used with RarEntry::getAttr on entries whose host OS is Microsoft Windows.

`RarEntry::ATTRIBUTE_WIN_DIRECTORY`  
Bit that represents a Windows entry with a directory attribute (entry is a directory). To be used with RarEntry::getAttr on entries whose host OS is Microsoft Windows. See also RarEntry::isDirectory, which also works with entries that were not added in WinRAR.

`RarEntry::ATTRIBUTE_WIN_ARCHIVE`  
Bit that represents a Windows entry with an archive attribute. To be used with RarEntry::getAttr on entries whose host OS is Microsoft Windows.

`RarEntry::ATTRIBUTE_WIN_DEVICE`  
Bit that represents a Windows entry with a device attribute. To be used with RarEntry::getAttr on entries whose host OS is Microsoft Windows.

`RarEntry::ATTRIBUTE_WIN_NORMAL`  
Bit that represents a Windows entry with a normal file attribute (entry is NOT a directory). To be used with RarEntry::getAttr on entries whose host OS is Microsoft Windows. See also RarEntry::isDirectory, which also works with entries that were not added in WinRAR.

`RarEntry::ATTRIBUTE_WIN_TEMPORARY`  
Bit that represents a Windows entry with a temporary attribute. To be used with RarEntry::getAttr on entries whose host OS is Microsoft Windows.

`RarEntry::ATTRIBUTE_WIN_SPARSE_FILE`  
Bit that represents a Windows entry with a sparse file attribute (file is an NTFS sparse file). To be used with RarEntry::getAttr on entries whose host OS is Microsoft Windows.

`RarEntry::ATTRIBUTE_WIN_REPARSE_POINT`  
Bit that represents a Windows entry with a reparse point attribute (entry is an NTFS reparse point, e.g. a directory junction or a mount file system). To be used with RarEntry::getAttr on entries whose host OS is Microsoft Windows.

`RarEntry::ATTRIBUTE_WIN_COMPRESSED`  
Bit that represents a Windows entry with a compressed attribute (NTFS only). To be used with RarEntry::getAttr on entries whose host OS is Microsoft Windows.

`RarEntry::ATTRIBUTE_WIN_OFFLINE`  
Bit that represents a Windows entry with an offline attribute (entry is offline and not accessible). To be used with RarEntry::getAttr on entries whose host OS is Microsoft Windows.

`RarEntry::ATTRIBUTE_WIN_NOT_CONTENT_INDEXED`  
Bit that represents a Windows entry with a not content indexed attribute (entry is to be indexed). To be used with RarEntry::getAttr on entries whose host OS is Microsoft Windows.

`RarEntry::ATTRIBUTE_WIN_ENCRYPTED`  
Bit that represents a Windows entry with an encrypted attribute (NTFS only). To be used with RarEntry::getAttr on entries whose host OS is Microsoft Windows.

`RarEntry::ATTRIBUTE_WIN_VIRTUAL`  
Bit that represents a Windows entry with a virtual attribute. To be used with RarEntry::getAttr on entries whose host OS is Microsoft Windows.

`RarEntry::ATTRIBUTE_UNIX_WORLD_EXECUTE`  
Bit that represents a UNIX entry that is world executable. To be used with RarEntry::getAttr on entries whose host OS is UNIX.

`RarEntry::ATTRIBUTE_UNIX_WORLD_WRITE`  
Bit that represents a UNIX entry that is world writable. To be used with RarEntry::getAttr on entries whose host OS is UNIX.

`RarEntry::ATTRIBUTE_UNIX_WORLD_READ`  
Bit that represents a UNIX entry that is world readable. To be used with RarEntry::getAttr on entries whose host OS is UNIX.

`RarEntry::ATTRIBUTE_UNIX_GROUP_EXECUTE`  
Bit that represents a UNIX entry that is group executable. To be used with RarEntry::getAttr on entries whose host OS is UNIX.

`RarEntry::ATTRIBUTE_UNIX_GROUP_WRITE`  
Bit that represents a UNIX entry that is group writable. To be used with RarEntry::getAttr on entries whose host OS is UNIX.

`RarEntry::ATTRIBUTE_UNIX_GROUP_READ`  
Bit that represents a UNIX entry that is group readable. To be used with RarEntry::getAttr on entries whose host OS is UNIX.

`RarEntry::ATTRIBUTE_UNIX_OWNER_EXECUTE`  
Bit that represents a UNIX entry that is owner executable. To be used with RarEntry::getAttr on entries whose host OS is UNIX.

`RarEntry::ATTRIBUTE_UNIX_OWNER_WRITE`  
Bit that represents a UNIX entry that is owner writable. To be used with RarEntry::getAttr on entries whose host OS is UNIX.

`RarEntry::ATTRIBUTE_UNIX_OWNER_READ`  
Bit that represents a UNIX entry that is owner readable. To be used with RarEntry::getAttr on entries whose host OS is UNIX.

`RarEntry::ATTRIBUTE_UNIX_STICKY`  
Bit that represents the UNIX sticky bit. To be used with RarEntry::getAttr on entries whose host OS is UNIX.

`RarEntry::ATTRIBUTE_UNIX_SETGID`  
Bit that represents the UNIX setgid attribute. To be used with RarEntry::getAttr on entries whose host OS is UNIX.

`RarEntry::ATTRIBUTE_UNIX_SETUID`  
Bit that represents the UNIX setuid attribute. To be used with RarEntry::getAttr on entries whose host OS is UNIX.

`RarEntry::ATTRIBUTE_UNIX_FINAL_QUARTET`  
Mask to isolate the last four bits (nibble) of UNIX attributes (\_S_IFMT, the type of file mask). To be used with RarEntry::getAttr on entries whose host OS is UNIX and with the constants [`RarEntry::ATTRIBUTE_UNIX_FIFO`](#rarentry.constants.attribute-unix-fifo), [`RarEntry::ATTRIBUTE_UNIX_CHAR_DEV`](#rarentry.constants.attribute-unix-char-dev), [`RarEntry::ATTRIBUTE_UNIX_DIRECTORY`](#rarentry.constants.attribute-unix-directory), [`RarEntry::ATTRIBUTE_UNIX_BLOCK_DEV`](#rarentry.constants.attribute-unix-block-dev), [`RarEntry::ATTRIBUTE_UNIX_REGULAR_FILE`](#rarentry.constants.attribute-unix-regular-file), [`RarEntry::ATTRIBUTE_UNIX_SYM_LINK`](#rarentry.constants.attribute-unix-sym-link) and [`RarEntry::ATTRIBUTE_UNIX_SOCKET`](#rarentry.constants.attribute-unix-socket).

`RarEntry::ATTRIBUTE_UNIX_FIFO`  
Unix FIFOs will have attributes whose last four bits have this value. To be used with RarEntry::getAttr on entries whose host OS is UNIX and with the constant [ `RarEntry::ATTRIBUTE_UNIX_FINAL_QUARTET`](#rarentry.constants.attribute-unix-final-quartet).

`RarEntry::ATTRIBUTE_UNIX_CHAR_DEV`  
Unix character devices will have attributes whose last four bits have this value. To be used with RarEntry::getAttr on entries whose host OS is UNIX and with the constant [ `RarEntry::ATTRIBUTE_UNIX_FINAL_QUARTET`](#rarentry.constants.attribute-unix-final-quartet).

`RarEntry::ATTRIBUTE_UNIX_DIRECTORY`  
Unix directories will have attributes whose last four bits have this value. To be used with RarEntry::getAttr on entries whose host OS is UNIX and with the constant [ `RarEntry::ATTRIBUTE_UNIX_FINAL_QUARTET`](#rarentry.constants.attribute-unix-final-quartet). See also RarEntry::isDirectory, which also works with entries that were added in other operating systems.

`RarEntry::ATTRIBUTE_UNIX_BLOCK_DEV`  
Unix block devices will have attributes whose last four bits have this value. To be used with RarEntry::getAttr on entries whose host OS is UNIX and with the constant [ `RarEntry::ATTRIBUTE_UNIX_FINAL_QUARTET`](#rarentry.constants.attribute-unix-final-quartet).

`RarEntry::ATTRIBUTE_UNIX_REGULAR_FILE`  
Unix regular files (not directories) will have attributes whose last four bits have this value. To be used with RarEntry::getAttr on entries whose host OS is UNIX and with the constant [ `RarEntry::ATTRIBUTE_UNIX_FINAL_QUARTET`](#rarentry.constants.attribute-unix-final-quartet). See also RarEntry::isDirectory, which also works with entries that were added in other operating systems.

`RarEntry::ATTRIBUTE_UNIX_SYM_LINK`  
Unix symbolic links will have attributes whose last four bits have this value. To be used with RarEntry::getAttr on entries whose host OS is UNIX and with the constant [ `RarEntry::ATTRIBUTE_UNIX_FINAL_QUARTET`](#rarentry.constants.attribute-unix-final-quartet).

`RarEntry::ATTRIBUTE_UNIX_SOCKET`  
Unix sockets will have attributes whose last four bits have this value. To be used with RarEntry::getAttr on entries whose host OS is UNIX and with the constant [ `RarEntry::ATTRIBUTE_UNIX_FINAL_QUARTET`](#rarentry.constants.attribute-unix-final-quartet).

</div>
