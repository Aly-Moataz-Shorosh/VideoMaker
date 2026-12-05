import {Scene} from './sk';
import {scenes1} from './scenes1';
import {scenes2} from './scenes2';
import {scenes3} from './scenes3';

// one explainer scene per short (key = short id, 01-56)
export const SCENES: Record<string, Scene> = {...scenes1, ...scenes2, ...scenes3};
