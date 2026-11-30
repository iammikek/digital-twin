<!-- Source: PHP Documentation, php/doc-en, reference/spl/recursivedirectoryiterator/getsubpathname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RecursiveDirectoryIterator::getSubPathname

Get sub path and name

# Description

    string RecursiveDirectoryIterator::getSubPathname()

Gets the sub path and filename.

# Parameters

# Return Values

The sub path (sub directory) and filename.

# Examples

<div id="recursivedirectoryiterator.getsubpathname.example.basic" class="example">

<div class="title">

`getSubPathname` example

</div>

```
    
      $directory = '/tmp';
      
      $it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($directory));
      
      foreach ($it as $file) {
          echo 'SubPathName: ' . $it->getSubPathname() . "\n";
          echo 'SubPath:     ' . $it->getSubPath() . "\n\n";
      }
    
    
```

        
         SubPathName: fruit/apple.xml
         SubPath:     fruit
         
         SubPathName: stuff.xml
         SubPath:     
         
         SubPathName: veggies/carrot.xml
         SubPath:     veggies
        
        

</div>

# See Also

RecursiveDirectoryIterator::getSubPath, RecursiveDirectoryIterator::key
