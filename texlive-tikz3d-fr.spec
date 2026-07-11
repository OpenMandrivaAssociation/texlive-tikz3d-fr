%global tl_name tikz3d-fr
%global tl_revision 75291

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.1.5
Release:	%{tl_revision}.1
Summary:	Work with some 3D figures
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/graphics/pgf/contrib/tikz3d-fr
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tikz3d-fr.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tikz3d-fr.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This is a package for working with some 3D figures.

