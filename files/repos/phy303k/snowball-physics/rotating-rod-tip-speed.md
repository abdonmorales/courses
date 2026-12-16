\documentclass{article}
\usepackage{amsmath}
\usepackage{physics}
\usepackage{graphicx}
\usepackage{float}

\title{Linear Speed of Rotating Rod Tip}
\author{Physics Analysis}
\date{\today}

\begin{document}
\maketitle

\section{Problem Statement}
A uniform rod of length $L$ is free to rotate about an axis at ground level. The rod makes an initial angle $\phi$ with the horizontal and is released from rest. Find the linear speed $v$ of the tip of the rod just before it strikes the ground.

\section{Solution}

\subsection{Angular Velocity}
From the previous analysis, we know the angular velocity $\omega$ of the rod just before it strikes the ground is:
\begin{equation}
\omega = \sqrt{\frac{3g\sin(\phi)}{L}}
\end{equation}

\subsection{Linear Speed of Rod Tip}
The linear speed $v$ of the tip of the rod is related to the angular velocity $\omega$ and the length $L$ of the rod by:
\begin{equation}
v = \omega L
\end{equation}

Substituting the expression for $\omega$, we get:
\begin{align*}
v &= \omega L \\
  &= \sqrt{\frac{3g\sin(\phi)}{L}} \cdot L \\
  &= \sqrt{3gL\sin(\phi)}
\end{align*}

Therefore, the linear speed of the tip of the rod just before it strikes the ground is:
\begin{equation}
\boxed{v = \sqrt{3gL\sin(\phi)}}
\end{equation}

\section{Analysis}
- The linear speed $v$ depends on the length $L$ of the rod and the initial angle $\phi$
- Longer rods and larger initial angles both result in higher tip speeds
- The dependence on $L$ is linear, while the dependence on $\sin(\phi)$ is through the square root
- This makes intuitive sense - increasing the radius (L/2) has a linear effect on the tip speed, while increasing the angle $\phi$ has a more moderate effect through the sine function

\end{document}
