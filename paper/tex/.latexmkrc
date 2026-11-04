# latexmk settings for paper/tex/main.tex.
# The Springer Nature class and its .bst live in the template folder, not beside
# main.tex (paper/notes/writing_scaffold.md §4, T1). The trailing separator keeps
# the default search path. At submission, copy sn-jnl.cls and
# sn-mathphys-num.bst next to main.tex instead.
# Windows TeX (MiKTeX, TeX Live) wants ';' even under Git Bash's perl ('msys').
my $sep = ($^O =~ /^(MSWin32|msys|cygwin)$/) ? ';' : ':';
my $tpl = 'springer_nature_template/sn-article-template';
$ENV{'TEXINPUTS'} = "./$tpl//" . $sep . ($ENV{'TEXINPUTS'} // '');
$ENV{'BSTINPUTS'} = "./$tpl/bst//" . $sep . ($ENV{'BSTINPUTS'} // '');
$pdf_mode = 1;
