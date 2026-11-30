<!-- Source: PHP Documentation, php/doc-en, reference/com/compersisthelper/savetofile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

COMPersistHelper::SaveToFile

Save object to file

# Description

    bool COMPersistHelper::SaveToFile(string $filename, [bool $remember = true])

Saves a copy of the object to the specified file.

# Parameters

`filename`  
The name of the file to which to save the object.

`remember`  
Indicates whether the `filename` parameter is to be used as the current working file. If `true`, `filename` becomes the current file and the object is supposed to clear its dirty flag after the save. If `false`, this save operation is a "Save A Copy As ..." operation. In this case, the current file is unchanged and the object is not supposed to clear its dirty flag.

# Return Values

# Errors/Exceptions

A `com_exception` is thrown if the associated object does not implement the COM interface IPersistFile, or when calling the IPersistFile::Save method failed.

# Examples

<div id="compersisthelper.savetofile.example.basic" class="example">

<div class="title">

Basic COMPersistHelper::saveToFile Usage

</div>

```
<?php
$word = new COM('Word.Application');
$doc = $word->Documents->Add();
$ph = new COMPersistHelper($doc);
$ph->SaveToFile('C:\\Users\\cmb\\Documents\\my.docx');
$word->Quit();
?>

   
```

</div>
