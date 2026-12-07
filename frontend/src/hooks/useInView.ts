import {useEffect,useRef,useState} from 'react';
import type {RefObject} from 'react';
export function useInView<T extends HTMLElement>():[RefObject<T>,boolean]{const ref=useRef<T>(null);const [visible,setVisible]=useState(false);useEffect(()=>{const node=ref.current;if(!node)return;const observer=new IntersectionObserver(([entry])=>{if(entry.isIntersecting){setVisible(true);observer.disconnect()}},{threshold:.15});observer.observe(node);return()=>observer.disconnect()},[]);return[ref,visible]}
